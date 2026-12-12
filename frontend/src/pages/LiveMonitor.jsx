import {
  BellRing, Camera, CameraOff, Cpu, Crosshair, Play, ScanFace, Square, UserCheck, UserX, Volume2, VolumeX, Wifi, WifiOff,
} from 'lucide-react'
import { useCallback, useEffect, useRef, useState } from 'react'
import AlertBanner from '../components/AlertBanner'
import CameraMonitor from '../components/CameraMonitor'
import MetricsHUD from '../components/MetricsHUD'
import StatusCard from '../components/StatusCard'
import { Badge, ErrorBox, PageHeader, Spinner, SuccessBox } from '../components/ui'
import { useAuth } from '../context/AuthContext'
import { useAudioAlert } from '../hooks/useAudioAlert'
import { useCamera } from '../hooks/useCamera'
import { useWebSocket } from '../hooks/useWebSocket'
import { monitorSocketUrl } from '../services/api'
import { EVENT_META, formatDuration } from '../utils/constants'

const MIN_FRAME_GAP = 66 // ms -> toi da ~15 FPS gui len server
const FRAME_TIMEOUT = 1000 // ms: khong nhan phan hoi -> gui frame moi
const STOP_TIMEOUT = 2000 // ms: cho server tra 'ended'
const RECENT_ALERTS = 8

const CLOSE_MESSAGES = {
  1008: 'Phiên đăng nhập không hợp lệ hoặc đã hết hạn.',
  1011: 'Máy chủ không khởi tạo được bộ nhận diện.',
  1013: 'Máy chủ đang bận hoặc CSDL chưa sẵn sàng, thử lại sau.',
  4404: 'Không tìm thấy phiên giám sát.',
  4409: 'Phiên giám sát đang mở ở một kết nối khác.',
}

const WS_BADGE = {
  idle: { tone: 'slate', text: 'Chưa kết nối', icon: WifiOff },
  connecting: { tone: 'sky', text: 'Đang kết nối...', icon: Wifi },
  reconnecting: { tone: 'amber', text: 'Đang kết nối lại...', icon: Wifi },
  open: { tone: 'emerald', text: 'Đã kết nối', icon: Wifi },
  closed: { tone: 'rose', text: 'Mất kết nối', icon: WifiOff },
}

function identityLabel(identity, faceidEnabled, userName) {
  if (!faceidEnabled) return { label: userName, known: true }
  if (!identity) return { label: 'Đang nhận diện...', known: true }
  if (!identity.name) return { label: 'Người lạ', known: false }
  return { label: identity.match ? identity.name : `${identity.name} (khác tài khoản)`, known: identity.match }
}

export default function LiveMonitor() {
  const { user, token, logout, refreshUser } = useAuth()
  const camera = useCamera()
  const [running, setRunning] = useState(false)
  const [stopping, setStopping] = useState(false)
  const [muted, setMuted] = useState(false)
  const [hello, setHello] = useState(null)
  const [phase, setPhase] = useState(null) // calibrating | monitoring
  const [calib, setCalib] = useState(null)
  const [frame, setFrame] = useState(null) // ban tin moi nhat co geometry (ve overlay)
  const [result, setResult] = useState(null) // ban tin 'result' moi nhat
  const [latency, setLatency] = useState(null)
  const [alerts, setAlerts] = useState([])
  const [notice, setNotice] = useState(null)
  const [success, setSuccess] = useState(null)
  const [error, setError] = useState(null)
  const [summary, setSummary] = useState(null)
  const [startedAt, setStartedAt] = useState(null)
  const [, setTick] = useState(0)

  const inflight = useRef({ busy: false, sentAt: 0 })
  const stopTimer = useRef(null)

  const level = running && phase === 'monitoring' ? result?.level ?? 0 : 0
  const audio = useAudioAlert({ level, type: result?.alert_type, enabled: running && !muted })

  const stopCamera = camera.stop
  const finish = useCallback(() => {
    clearTimeout(stopTimer.current)
    setRunning(false)
    setStopping(false)
    stopCamera()
    inflight.current.busy = false
  }, [stopCamera])

  const onMessage = useCallback(
    (msg) => {
      switch (msg.type) {
        case 'hello':
          setHello(msg)
          setPhase(msg.phase)
          inflight.current.busy = false
          break
        case 'calibration':
          setPhase(msg.phase)
          setCalib(msg)
          if (msg.geometry !== undefined) setFrame(msg)
          inflight.current.busy = false
          if (msg.baseline) {
            setSuccess('Hiệu chỉnh xong — đã lưu thông số chuẩn của bạn. Bắt đầu giám sát.')
            setResult(null)
            refreshUser().catch(() => {})
          }
          break
        case 'result':
          setPhase('monitoring')
          setFrame(msg)
          setResult(msg)
          setLatency(Math.round(performance.now() - inflight.current.sentAt))
          inflight.current.busy = false
          if (msg.event) setAlerts((a) => [{ ...msg.event, at: Date.now() }, ...a].slice(0, RECENT_ALERTS))
          break
        case 'warning':
          setNotice(msg.message)
          break
        case 'error':
          inflight.current.busy = false
          if (msg.fatal) {
            setError(msg.message)
          } else if (msg.code === 'calibration_failed') {
            setNotice(`${msg.message} Đang hiệu chỉnh lại...`)
          } else {
            setNotice(msg.message)
          }
          break
        case 'ended':
          setSummary(msg.summary)
          finish()
          break
        default:
          break
      }
    },
    [finish, refreshUser],
  )

  const onClose = useCallback(
    (ev) => {
      inflight.current.busy = false
      if (ev.code === 1008) {
        finish()
        logout('Phiên đăng nhập đã hết hạn, vui lòng đăng nhập lại.')
        return
      }
      if (ev.code === 1000 || ev.code in CLOSE_MESSAGES) {
        if (ev.code !== 1000) setError((e) => e || CLOSE_MESSAGES[ev.code])
        if (ev.code !== 1013) finish()
      }
    },
    [finish, logout],
  )

  const getUrl = useCallback(() => monitorSocketUrl(token), [token])
  const ws = useWebSocket(getUrl, { enabled: running, onMessage, onClose })
  const { status: wsStatus, send: wsSend, bufferedAmount } = ws
  const { status: camStatus, captureBlob } = camera

  // Het lan thu ket noi lai -> dung han
  useEffect(() => {
    if (running && wsStatus === 'closed') {
      setError((e) => e || 'Không kết nối được máy chủ giám sát. Kiểm tra backend rồi thử lại.')
      finish()
    }
  }, [running, wsStatus, finish])

  // Camera bi rut / bi tat giua chung -> dung phien (loi hien thi tu useCamera)
  useEffect(() => {
    if (running && camStatus === 'error') {
      wsSend({ type: 'stop' })
      finish()
    }
  }, [running, camStatus, wsSend, finish])

  // Vong gui frame: chi gui frame moi khi frame truoc da co ket qua (hoac qua 1s)
  useEffect(() => {
    if (!running || stopping || wsStatus !== 'open' || camStatus !== 'ready') return undefined
    inflight.current.busy = false
    let alive = true
    const id = setInterval(async () => {
      const f = inflight.current
      const now = performance.now()
      if (now - f.sentAt < MIN_FRAME_GAP) return
      if (f.busy && now - f.sentAt < FRAME_TIMEOUT) return
      if (bufferedAmount() > 512 * 1024) return
      f.busy = true
      f.sentAt = now
      const blob = await captureBlob(480, 0.7)
      if (!alive) return
      if (!blob || !wsSend(blob)) f.busy = false
    }, 20)
    return () => {
      alive = false
      clearInterval(id)
    }
  }, [running, stopping, wsStatus, camStatus, captureBlob, wsSend, bufferedAmount])

  // Dong ho thoi luong phien
  useEffect(() => {
    if (!running) return undefined
    const id = setInterval(() => setTick((t) => t + 1), 1000)
    return () => clearInterval(id)
  }, [running])

  useEffect(() => () => clearTimeout(stopTimer.current), [])

  const start = async () => {
    audio.unlock() // trinh duyet chi cho phat am thanh sau thao tac nguoi dung
    setError(null)
    setNotice(null)
    setSuccess(null)
    setSummary(null)
    setHello(null)
    setPhase(null)
    setCalib(null)
    setFrame(null)
    setResult(null)
    setAlerts([])
    setLatency(null)
    if (await camera.start()) {
      setStartedAt(Date.now())
      setRunning(true)
    }
  }

  const stop = () => {
    if (ws.status !== 'open' || !ws.send({ type: 'stop' })) {
      finish()
      return
    }
    setStopping(true)
    stopTimer.current = setTimeout(finish, STOP_TIMEOUT)
  }

  const recalibrate = () => {
    setSuccess(null)
    setNotice(null)
    setResult(null)
    ws.send({ type: 'calibrate' })
  }

  const faceidEnabled = !!hello?.faceid_enabled
  const { label, known } = identityLabel(frame?.identity, faceidEnabled, user?.name)
  const calibrating = running && phase === 'calibrating'
  const wsBadge = WS_BADGE[running ? ws.status : 'idle']
  const WsIcon = wsBadge.icon
  const noFace = running && frame && !frame.face

  return (
    <div>
      <PageHeader
        title="Giám sát trực tiếp"
        subtitle="Camera trình duyệt → máy chủ AI (MediaPipe + ExtraTrees) → cảnh báo real-time"
        actions={
          <>
            <Badge tone={wsBadge.tone}><WsIcon className="h-3 w-3" /> {wsBadge.text}</Badge>
            {hello && <Badge tone="slate">Phiên #{hello.session_id}</Badge>}
          </>
        }
      />

      <div className="grid gap-6 xl:grid-cols-3">
        {/* Cot trai: camera + dieu khien */}
        <div className="space-y-4 xl:col-span-2">
          <CameraMonitor videoRef={camera.videoRef} result={running ? frame : null} label={label} labelKnown={known} level={level}>
            {!running && (
              <div className="absolute inset-0 flex flex-col items-center justify-center gap-4 bg-slate-950/85 p-6 text-center">
                <CameraOff className="h-12 w-12 text-slate-600" />
                <div>
                  <p className="font-medium text-slate-200">Camera đang tắt</p>
                  <p className="mt-1 max-w-sm text-sm text-slate-400">
                    Bấm <b>Bắt đầu giám sát</b> và cho phép trình duyệt dùng camera. Âm thanh cảnh báo sẽ được bật cùng lúc.
                  </p>
                </div>
                <button type="button" className="btn-primary px-6 py-2.5" onClick={start} disabled={camera.status === 'starting'}>
                  {camera.status === 'starting' ? <Spinner className="h-4 w-4" /> : <Play className="h-4 w-4" />}
                  Bắt đầu giám sát
                </button>
              </div>
            )}
            {running && !hello && (
              <div className="absolute inset-0 flex items-center justify-center gap-3 bg-slate-950/60 text-slate-200">
                <Spinner /> Đang khởi tạo bộ nhận diện...
              </div>
            )}
            {calibrating && calib && (
              <div className="absolute inset-x-0 top-0 bg-slate-950/75 p-4 backdrop-blur-sm">
                <div className="flex items-center justify-between text-sm">
                  <span className="flex items-center gap-2 font-medium text-sky-300">
                    <Crosshair className="h-4 w-4" /> Đang hiệu chỉnh — nhìn thẳng camera, mắt mở tự nhiên
                  </span>
                  <span className="font-mono text-slate-300">{Math.round((calib.progress ?? 0) * 100)}%</span>
                </div>
                <div className="mt-2 h-2 overflow-hidden rounded-full bg-slate-800">
                  <div className="h-full bg-sky-400 transition-[width] duration-200" style={{ width: `${(calib.progress ?? 0) * 100}%` }} />
                </div>
                <p className="mt-1.5 text-xs text-slate-400">
                  {calib.face ? `Đã ghi ${calib.frames_ok} khung hình hợp lệ` : 'Chưa thấy khuôn mặt — hãy ngồi vào giữa khung hình'}
                </p>
              </div>
            )}
            {noFace && !calibrating && level === 0 && (
              <div className="absolute inset-x-0 top-0 bg-slate-950/70 px-4 py-2 text-center text-sm text-slate-300">
                Không thấy khuôn mặt trong khung hình
              </div>
            )}
            {running && <AlertBanner level={level} type={result?.alert_type} />}
          </CameraMonitor>

          <div className="flex flex-wrap items-center gap-2">
            {running ? (
              <button type="button" className="btn-danger" onClick={stop} disabled={stopping}>
                {stopping ? <Spinner className="h-4 w-4" /> : <Square className="h-4 w-4" />} Dừng giám sát
              </button>
            ) : (
              <button type="button" className="btn-primary" onClick={start} disabled={camera.status === 'starting'}>
                <Camera className="h-4 w-4" /> Bắt đầu giám sát
              </button>
            )}
            <button
              type="button"
              className="btn-secondary"
              onClick={recalibrate}
              disabled={!running || ws.status !== 'open' || calibrating || stopping}
              title={`Ghi ${hello?.calibration_seconds ?? 8} giây khuôn mặt bình thường để làm mốc`}
            >
              <Crosshair className="h-4 w-4" /> Hiệu chỉnh ({hello?.calibration_seconds ?? 8}s)
            </button>
            <button type="button" className="btn-secondary" onClick={() => setMuted((m) => !m)} aria-pressed={muted}>
              {muted ? <VolumeX className="h-4 w-4" /> : <Volume2 className="h-4 w-4" />} {muted ? 'Đang tắt tiếng' : 'Âm thanh bật'}
            </button>
            <button
              type="button"
              className="btn-secondary"
              onClick={() => {
                audio.unlock()
                audio.testBeep()
              }}
            >
              <BellRing className="h-4 w-4" /> Thử âm báo
            </button>
            {running && startedAt && (
              <span className="ml-auto font-mono text-sm text-slate-400">{formatDuration((Date.now() - startedAt) / 1000)}</span>
            )}
          </div>

          <ErrorBox>{camera.error || error}</ErrorBox>
          {notice && (
            <div className="flex items-start justify-between gap-3 rounded-xl border border-amber-500/40 bg-amber-500/10 px-3 py-2.5 text-sm text-amber-200">
              <span>{notice}</span>
              <button type="button" className="text-amber-300 hover:text-amber-100" onClick={() => setNotice(null)} aria-label="Đóng">×</button>
            </div>
          )}
          <SuccessBox>{success}</SuccessBox>
          {!running && !user?.is_calibrated && !summary && (
            <div className="rounded-xl border border-sky-500/30 bg-sky-500/10 px-3 py-2.5 text-sm text-sky-200">
              Bạn chưa hiệu chỉnh. Khi bắt đầu, hệ thống sẽ tự hiệu chỉnh {hello?.calibration_seconds ?? 8} giây đầu — hãy nhìn thẳng camera.
            </div>
          )}

          {summary && <SessionSummary summary={summary} />}
        </div>

        {/* Cot phai: trang thai + chi so */}
        <div className="space-y-4">
          <StatusCard
            status={calibrating ? null : result?.status}
            confidence={calibrating ? null : result?.confidence}
            level={level}
          />
          <MetricsHUD metrics={running && !calibrating ? result?.metrics : null} fps={running ? result?.fps : null} latency={running ? latency : null} />

          <div className="card space-y-3 p-4 text-sm">
            <h3 className="font-semibold text-slate-200">Nhận diện & mô hình</h3>
            <InfoRow icon={faceidEnabled ? (known ? UserCheck : UserX) : ScanFace} label="Tài xế">
              {!running ? '—' : faceidEnabled ? (
                <span className={known ? 'text-emerald-300' : 'text-orange-300'}>
                  {label}
                  {frame?.identity?.score != null && <span className="ml-1 font-mono text-xs text-slate-500">({frame.identity.score.toFixed(2)})</span>}
                </span>
              ) : (
                <span className="text-slate-400">FaceID tắt (chưa đăng ký khuôn mặt)</span>
              )}
            </InfoRow>
            <InfoRow icon={Cpu} label="Mô hình trạng thái">{hello?.ai?.state_model?.label ?? '—'}</InfoRow>
            <InfoRow icon={Cpu} label="Mô hình biểu cảm">
              {hello?.ai?.expression_model?.framework
                ? `${hello.ai.expression_model.framework} · ${hello.ai.expression_model.file}`
                : 'Không dùng'}
            </InfoRow>
            {result?.expression && (
              <InfoRow icon={ScanFace} label="Biểu cảm">
                {result.expression.label} ({Math.round(result.expression.confidence * 100)}%)
              </InfoRow>
            )}
            {result?.dropped_frames > 0 && (
              <p className="text-xs text-slate-500">Đã bỏ qua {result.dropped_frames} khung hình cũ để giữ độ trễ thấp.</p>
            )}
          </div>

          <div className="card p-4">
            <h3 className="mb-3 text-sm font-semibold text-slate-200">Cảnh báo gần đây</h3>
            {alerts.length === 0 ? (
              <p className="text-sm text-slate-500">Chưa có cảnh báo trong phiên này.</p>
            ) : (
              <ul className="space-y-2">
                {alerts.map((a) => (
                  <li key={`${a.t}-${a.type}`} className="flex items-center justify-between gap-2 text-sm">
                    <span className="flex items-center gap-2">
                      <span className="h-2.5 w-2.5 rounded-full" style={{ background: EVENT_META[a.type]?.color }} />
                      {EVENT_META[a.type]?.label ?? a.type}
                      <Badge tone={a.level >= 2 ? 'rose' : 'amber'}>Mức {a.level}</Badge>
                    </span>
                    <span className="font-mono text-xs text-slate-500">{new Date(a.at).toLocaleTimeString('vi-VN', { hour12: false })}</span>
                  </li>
                ))}
              </ul>
            )}
          </div>
        </div>
      </div>
    </div>
  )
}

function InfoRow({ icon: Icon, label, children }) {
  return (
    <div className="flex items-start justify-between gap-3">
      <span className="flex items-center gap-2 text-slate-400"><Icon className="h-4 w-4" /> {label}</span>
      <span className="text-right text-slate-200">{children}</span>
    </div>
  )
}

function SessionSummary({ summary }) {
  const states = summary.state_seconds ?? {}
  const total = Object.values(states).reduce((a, b) => a + b, 0)
  const counts = summary.event_counts ?? {}
  return (
    <div className="card p-4">
      <h3 className="text-sm font-semibold text-slate-200">Tóm tắt phiên vừa kết thúc</h3>
      <div className="mt-3 grid gap-3 text-sm sm:grid-cols-3">
        <div>
          <p className="text-slate-400">Thời gian giám sát</p>
          <p className="font-semibold text-white">{formatDuration(total)}</p>
        </div>
        <div>
          <p className="text-slate-400">Tỉ lệ tỉnh táo</p>
          <p className="font-semibold text-emerald-300">{total ? `${Math.round((100 * (states.tinh_tao ?? 0)) / total)}%` : '—'}</p>
        </div>
        <div>
          <p className="text-slate-400">Số cảnh báo</p>
          <p className="font-semibold text-white">
            {Object.values(counts).reduce((a, b) => a + b, 0)}
            {Object.entries(counts).length > 0 && (
              <span className="ml-2 text-xs font-normal text-slate-400">
                ({Object.entries(counts).map(([t, n]) => `${EVENT_META[t]?.label ?? t}: ${n}`).join(', ')})
              </span>
            )}
          </p>
        </div>
      </div>
    </div>
  )
}

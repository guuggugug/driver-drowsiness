import { Camera, CheckCircle2, Crosshair, RefreshCw, ScanFace, TriangleAlert, Users } from 'lucide-react'
import { useCallback, useEffect, useRef, useState } from 'react'
import { Badge, ErrorBox, PageHeader, Spinner, SuccessBox } from '../components/ui'
import { useAuth } from '../context/AuthContext'
import { useCamera } from '../hooks/useCamera'
import { errorMessage, usersApi } from '../services/api'
import { formatDateTime } from '../utils/constants'

// Dang ky khuon mat da goc (giong enroll.py ban desktop): 10 giay, 5 huong nhin
const ENROLL_SECONDS = 10
const ENROLL_INTERVAL = 330 // ms -> ~30 anh
const ENROLL_PROMPTS = ['Nhìn THẲNG vào camera', 'Xoay mặt sang TRÁI', 'Xoay mặt sang PHẢI', 'Ngẩng LÊN một chút', 'Cúi XUỐNG một chút']
// Hieu chinh: 8 giay nhin thang, mat mo tu nhien
const CALIB_SECONDS = 8
const CALIB_INTERVAL = 250 // ms -> ~32 anh

const STAGE_TEXT = {
  enroll: 'Đang ghi khuôn mặt đa góc',
  enroll_upload: 'Đang trích xuất đặc trưng khuôn mặt (SFace)...',
  calib: 'Đang hiệu chỉnh — nhìn thẳng, mắt mở tự nhiên',
  calib_upload: 'Đang tính thông số chuẩn (baseline)...',
}

/** Chup anh tu camera trong `seconds` giay, moi `interval` ms. */
function captureSeries(capture, seconds, interval, onTick) {
  return new Promise((resolve) => {
    const images = []
    const t0 = performance.now()
    const id = setInterval(() => {
      const elapsed = (performance.now() - t0) / 1000
      const img = capture(480, 0.85)
      if (img) images.push(img)
      onTick(Math.min(1, elapsed / seconds), elapsed)
      if (elapsed >= seconds) {
        clearInterval(id)
        resolve(images)
      }
    }, interval)
  })
}

export default function Enrollment() {
  const { user, isAdmin, refreshUser } = useAuth()
  const camera = useCamera()
  const [users, setUsers] = useState([])
  const [target, setTarget] = useState(user?.name ?? '')
  const [stage, setStage] = useState('idle') // idle | enroll | enroll_upload | calib | calib_upload
  const [progress, setProgress] = useState(0)
  const [prompt, setPrompt] = useState('')
  const [error, setError] = useState(null)
  const [enrollResult, setEnrollResult] = useState(null)
  const [calibResult, setCalibResult] = useState(null)
  const mounted = useRef(true)

  useEffect(() => {
    mounted.current = true
    return () => {
      mounted.current = false
    }
  }, [])

  const loadUsers = useCallback(() => {
    usersApi.list().then(setUsers).catch((err) => setError(errorMessage(err, 'Không tải được danh sách tài xế')))
  }, [])

  useEffect(() => {
    loadUsers()
  }, [loadUsers])

  const busy = stage !== 'idle'
  const targetUser = users.find((u) => u.name === target) ?? (target === user?.name ? user : null)

  const ensureCamera = async () => (camera.status === 'ready' ? true : camera.start())

  const afterSave = async () => {
    loadUsers()
    if (target === user?.name) await refreshUser().catch(() => {})
  }

  const doEnroll = async () => {
    setStage('enroll')
    const images = await captureSeries(camera.captureDataUrl, ENROLL_SECONDS, ENROLL_INTERVAL, (p, elapsed) => {
      setProgress(p)
      setPrompt(ENROLL_PROMPTS[Math.min(ENROLL_PROMPTS.length - 1, Math.floor(elapsed / (ENROLL_SECONDS / ENROLL_PROMPTS.length)))])
    })
    if (!mounted.current) return false
    setStage('enroll_upload')
    const res = await usersApi.enroll(target, images, true)
    setEnrollResult(res)
    return true
  }

  const doCalibrate = async () => {
    setStage('calib')
    setPrompt('Nhìn THẲNG vào camera, mắt mở tự nhiên, ngồi như khi lái xe')
    const images = await captureSeries(camera.captureDataUrl, CALIB_SECONDS, CALIB_INTERVAL, (p) => setProgress(p))
    if (!mounted.current) return false
    setStage('calib_upload')
    setCalibResult(await usersApi.calibrate(target, images))
    return true
  }

  const run = async (withEnroll) => {
    setError(null)
    setEnrollResult(null)
    setCalibResult(null)
    if (!target) {
      setError('Hãy chọn tài xế.')
      return
    }
    if (!(await ensureCamera())) return
    try {
      if (withEnroll && !(await doEnroll())) return
      if (!(await doCalibrate())) return
      await afterSave()
    } catch (err) {
      if (mounted.current) {
        setError(errorMessage(err))
        await afterSave()
      }
    } finally {
      if (mounted.current) {
        setStage('idle')
        setProgress(0)
        setPrompt('')
      }
    }
  }

  return (
    <div>
      <PageHeader
        title="Tài xế & Khuôn mặt"
        subtitle="Đăng ký khuôn mặt để nhận diện (FaceID) và hiệu chỉnh thông số chuẩn của từng tài xế"
      />

      <div className="grid gap-6 xl:grid-cols-5">
        <div className="space-y-4 xl:col-span-3">
          <div className="relative aspect-[4/3] w-full overflow-hidden rounded-2xl bg-black">
            <video ref={camera.videoRef} playsInline muted className="h-full w-full -scale-x-100 object-cover" />
            {camera.status !== 'ready' && (
              <div className="absolute inset-0 flex flex-col items-center justify-center gap-3 bg-slate-950/85 text-center">
                <Camera className="h-10 w-10 text-slate-600" />
                <button type="button" className="btn-secondary" onClick={() => camera.start()} disabled={camera.status === 'starting'}>
                  {camera.status === 'starting' ? <Spinner className="h-4 w-4" /> : <Camera className="h-4 w-4" />} Bật camera
                </button>
              </div>
            )}
            {busy && (
              <>
                <div className="pointer-events-none absolute left-1/2 top-1/2 h-[62%] w-[42%] -translate-x-1/2 -translate-y-1/2 rounded-[50%] border-2 border-dashed border-sky-400/70" />
                <div className="absolute inset-x-0 bottom-0 bg-slate-950/80 p-4 backdrop-blur-sm">
                  <div className="flex items-center justify-between gap-3">
                    <p className="flex items-center gap-2 text-sm font-medium text-sky-300">
                      {stage.endsWith('upload') && <Spinner className="h-4 w-4" />}
                      {STAGE_TEXT[stage]}
                    </p>
                    {!stage.endsWith('upload') && <span className="font-mono text-sm text-slate-300">{Math.round(progress * 100)}%</span>}
                  </div>
                  {!stage.endsWith('upload') && (
                    <>
                      <p className="mt-2 text-center text-lg font-semibold text-white">{prompt}</p>
                      <div className="mt-2 h-2 overflow-hidden rounded-full bg-slate-800">
                        <div className="h-full bg-sky-400 transition-[width] duration-200" style={{ width: `${progress * 100}%` }} />
                      </div>
                    </>
                  )}
                </div>
              </>
            )}
          </div>

          <div className="card space-y-4 p-5">
            {isAdmin && (
              <div>
                <label htmlFor="target" className="label">Tài xế</label>
                <select id="target" className="input" value={target} onChange={(e) => setTarget(e.target.value)} disabled={busy}>
                  {users.map((u) => (
                    <option key={u.id} value={u.name}>{u.name} — {u.email}</option>
                  ))}
                </select>
              </div>
            )}
            <div className="flex flex-wrap gap-2">
              <button type="button" className="btn-primary" onClick={() => run(true)} disabled={busy}>
                <ScanFace className="h-4 w-4" /> Đăng ký khuôn mặt + hiệu chỉnh ({ENROLL_SECONDS}s + {CALIB_SECONDS}s)
              </button>
              <button type="button" className="btn-secondary" onClick={() => run(false)} disabled={busy}>
                <Crosshair className="h-4 w-4" /> Chỉ hiệu chỉnh ({CALIB_SECONDS}s)
              </button>
            </div>
            <ul className="list-disc space-y-1 pl-5 text-sm text-slate-400">
              <li>Ngồi ở vị trí lái quen thuộc, đủ ánh sáng, khuôn mặt nằm trong khung oval.</li>
              <li>Bước 1 (khuôn mặt): làm theo hướng dẫn — thẳng, trái, phải, lên, xuống — mỗi hướng 2 giây.</li>
              <li>Bước 2 (hiệu chỉnh): nhìn thẳng, mắt mở tự nhiên, không ngáp — dùng làm mốc chuẩn cho EAR, pitch, blink.</li>
            </ul>
            <ErrorBox>{camera.error || error}</ErrorBox>
            {enrollResult && (
              <div className="space-y-2">
                <SuccessBox>
                  Đã lưu {enrollResult.saved} mẫu khuôn mặt cho {enrollResult.user.name}
                  {enrollResult.images_without_face > 0 && ` (bỏ qua ${enrollResult.images_without_face}/${enrollResult.images_received} ảnh không thấy mặt)`}.
                </SuccessBox>
                {enrollResult.warning && (
                  <div className="flex items-start gap-2 rounded-xl border border-amber-500/40 bg-amber-500/10 px-3 py-2.5 text-sm text-amber-200">
                    <TriangleAlert className="mt-0.5 h-4 w-4 shrink-0" />
                    <span>{enrollResult.warning}</span>
                  </div>
                )}
              </div>
            )}
            {calibResult && (
              <SuccessBox>
                Hiệu chỉnh xong từ {calibResult.frames_used}/{calibResult.images_received} khung hình — EAR chuẩn{' '}
                {calibResult.baseline.ear?.toFixed(3)}, pitch {calibResult.baseline.pitch?.toFixed(3)}, blink{' '}
                {calibResult.baseline.blink?.toFixed(3)}.
              </SuccessBox>
            )}
          </div>
        </div>

        <div className="space-y-4 xl:col-span-2">
          {targetUser && <ProfileCard u={targetUser} />}
          <div className="card overflow-hidden">
            <div className="flex items-center justify-between border-b border-slate-800 px-4 py-3">
              <h3 className="flex items-center gap-2 text-sm font-semibold text-slate-200">
                <Users className="h-4 w-4" /> {isAdmin ? 'Tất cả tài xế' : 'Hồ sơ của bạn'}
              </h3>
              <button type="button" className="text-slate-400 hover:text-slate-100" onClick={loadUsers} aria-label="Tải lại">
                <RefreshCw className="h-4 w-4" />
              </button>
            </div>
            <ul className="divide-y divide-slate-800">
              {users.map((u) => (
                <li key={u.id}>
                  <button
                    type="button"
                    disabled={!isAdmin || busy}
                    onClick={() => setTarget(u.name)}
                    className={`flex w-full items-center justify-between gap-3 px-4 py-3 text-left text-sm transition enabled:hover:bg-slate-800/60 ${
                      u.name === target ? 'bg-sky-500/10' : ''
                    }`}
                  >
                    <span className="min-w-0">
                      <span className="block truncate font-medium text-slate-100">{u.name}</span>
                      <span className="block truncate text-xs text-slate-500">{u.email}</span>
                    </span>
                    <span className="flex shrink-0 flex-wrap justify-end gap-1">
                      {u.role === 'admin' && <Badge tone="violet">Admin</Badge>}
                      <Badge tone={u.has_face_enrolled ? 'sky' : 'slate'}>{u.faces_count} mẫu mặt</Badge>
                      <Badge tone={u.is_calibrated ? 'emerald' : 'amber'}>{u.is_calibrated ? 'Đã hiệu chỉnh' : 'Chưa hiệu chỉnh'}</Badge>
                    </span>
                  </button>
                </li>
              ))}
            </ul>
          </div>
        </div>
      </div>
    </div>
  )
}

function ProfileCard({ u }) {
  const rows = [
    ['EAR chuẩn', u.base_ear],
    ['Pitch chuẩn', u.base_pitch],
    ['Blink chuẩn', u.base_blink],
  ]
  return (
    <div className="card p-5">
      <div className="flex items-center justify-between">
        <h3 className="font-semibold text-white">{u.name}</h3>
        {u.is_calibrated ? (
          <Badge tone="emerald"><CheckCircle2 className="h-3 w-3" /> Đã hiệu chỉnh</Badge>
        ) : (
          <Badge tone="amber"><TriangleAlert className="h-3 w-3" /> Chưa hiệu chỉnh</Badge>
        )}
      </div>
      <p className="mt-0.5 text-xs text-slate-500">Tạo lúc {formatDateTime(u.created_at)}</p>
      <dl className="mt-4 grid grid-cols-2 gap-3 text-sm">
        <div className="rounded-xl bg-slate-950/60 p-3">
          <dt className="text-xs text-slate-500">Mẫu khuôn mặt</dt>
          <dd className="font-medium text-slate-100">{u.faces_count}</dd>
        </div>
        {rows.map(([k, v]) => (
          <div key={k} className="rounded-xl bg-slate-950/60 p-3">
            <dt className="text-xs text-slate-500">{k}</dt>
            <dd className="font-mono text-slate-100">{v != null ? v.toFixed(3) : '—'}</dd>
          </div>
        ))}
      </dl>
    </div>
  )
}

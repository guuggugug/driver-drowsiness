import { ChevronLeft, ChevronRight, History as HistoryIcon, ListX, RefreshCw, X } from 'lucide-react'
import { useCallback, useEffect, useState } from 'react'
import { EventsStackedBar } from '../components/Charts'
import { Badge, EmptyState, ErrorBox, PageHeader, Spinner } from '../components/ui'
import { useAuth } from '../context/AuthContext'
import { errorMessage, eventsApi, sessionsApi, statsApi, usersApi } from '../services/api'
import { EVENT_META, EVENT_TYPES, formatDateTime, formatDuration } from '../utils/constants'

const PAGE_SIZE = 15

function EventCounts({ counts }) {
  const entries = EVENT_TYPES.filter((t) => counts?.[t])
  if (!entries.length) return <span className="text-slate-500">—</span>
  return (
    <div className="flex flex-wrap gap-1">
      {entries.map((t) => (
        <span key={t} className="inline-flex items-center gap-1 rounded-full bg-slate-800 px-2 py-0.5 text-xs text-slate-300">
          <span className="h-2 w-2 rounded-full" style={{ background: EVENT_META[t].color }} />
          {EVENT_META[t].label} {counts[t]}
        </span>
      ))}
    </div>
  )
}

export default function History() {
  const { isAdmin } = useAuth()
  const [drivers, setDrivers] = useState([])
  const [userId, setUserId] = useState('')
  const [page, setPage] = useState(0)
  const [data, setData] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)
  const [selected, setSelected] = useState(null)

  useEffect(() => {
    if (!isAdmin) return
    usersApi.list().then(setDrivers).catch((err) => setError(errorMessage(err)))
  }, [isAdmin])

  const load = useCallback(async () => {
    setLoading(true)
    setError(null)
    try {
      setData(
        await sessionsApi.list({ limit: PAGE_SIZE, offset: page * PAGE_SIZE, kind: 'monitor', ...(userId ? { user_id: userId } : {}) }),
      )
    } catch (err) {
      setError(errorMessage(err, 'Không tải được danh sách phiên'))
    } finally {
      setLoading(false)
    }
  }, [page, userId])

  useEffect(() => {
    load()
  }, [load])

  const pages = data ? Math.max(1, Math.ceil(data.total / PAGE_SIZE)) : 1

  return (
    <div>
      <PageHeader
        title="Lịch sử phiên giám sát"
        subtitle="Chọn một phiên để xem chi tiết các cảnh báo"
        actions={
          <>
            {isAdmin && (
              <select
                className="input w-auto py-2"
                value={userId}
                onChange={(e) => {
                  setUserId(e.target.value)
                  setPage(0)
                  setSelected(null)
                }}
                aria-label="Chọn tài xế"
              >
                <option value="">Tất cả tài xế</option>
                {drivers.map((d) => (
                  <option key={d.id} value={d.id}>{d.name}</option>
                ))}
              </select>
            )}
            <button type="button" className="btn-secondary px-2.5" onClick={load} disabled={loading} aria-label="Tải lại">
              {loading ? <Spinner className="h-4 w-4" /> : <RefreshCw className="h-4 w-4" />}
            </button>
          </>
        }
      />
      <ErrorBox className="mb-4">{error}</ErrorBox>

      <div className="grid gap-6 2xl:grid-cols-5">
        <div className="card overflow-hidden 2xl:col-span-3">
          <div className="overflow-x-auto">
            <table className="w-full text-left text-sm">
              <thead className="border-b border-slate-800 bg-slate-900 text-xs uppercase tracking-wide text-slate-500">
                <tr>
                  <th className="px-4 py-3 font-medium">#</th>
                  {isAdmin && <th className="px-4 py-3 font-medium">Tài xế</th>}
                  <th className="px-4 py-3 font-medium">Bắt đầu</th>
                  <th className="px-4 py-3 font-medium">Thời lượng</th>
                  <th className="px-4 py-3 font-medium">Cảnh báo</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-800">
                {data?.items.map((s) => (
                  <tr
                    key={s.id}
                    onClick={() => setSelected(s)}
                    onKeyDown={(e) => (e.key === 'Enter' || e.key === ' ') && setSelected(s)}
                    tabIndex={0}
                    className={`cursor-pointer transition hover:bg-slate-800/60 focus:bg-slate-800/60 focus:outline-none ${
                      selected?.id === s.id ? 'bg-sky-500/10' : ''
                    }`}
                  >
                    <td className="px-4 py-3 font-mono text-slate-400">{s.id}</td>
                    {isAdmin && <td className="px-4 py-3 text-slate-200">{s.user_name}</td>}
                    <td className="whitespace-nowrap px-4 py-3 text-slate-300">{formatDateTime(s.started_at)}</td>
                    <td className="whitespace-nowrap px-4 py-3 text-slate-300">
                      {s.ended_at ? formatDuration(s.duration_seconds) : <Badge tone="emerald">Đang chạy</Badge>}
                    </td>
                    <td className="px-4 py-3"><EventCounts counts={s.event_counts} /></td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          {data && data.total === 0 && (
            <EmptyState icon={HistoryIcon} title="Chưa có phiên giám sát nào">
              Bắt đầu một phiên ở trang Giám sát trực tiếp để xem lịch sử tại đây.
            </EmptyState>
          )}
          {data && data.total > 0 && (
            <div className="flex items-center justify-between border-t border-slate-800 px-4 py-3 text-sm text-slate-400">
              <span>{data.total} phiên · trang {page + 1}/{pages}</span>
              <div className="flex gap-2">
                <button type="button" className="btn-secondary px-2.5 py-1.5" disabled={page === 0 || loading}
                  onClick={() => setPage((p) => p - 1)} aria-label="Trang trước">
                  <ChevronLeft className="h-4 w-4" />
                </button>
                <button type="button" className="btn-secondary px-2.5 py-1.5" disabled={page + 1 >= pages || loading}
                  onClick={() => setPage((p) => p + 1)} aria-label="Trang sau">
                  <ChevronRight className="h-4 w-4" />
                </button>
              </div>
            </div>
          )}
        </div>

        <div className="2xl:col-span-2">
          {selected ? (
            <SessionDetail session={selected} onClose={() => setSelected(null)} />
          ) : (
            <div className="card">
              <EmptyState icon={ListX} title="Chưa chọn phiên">Bấm vào một dòng trong bảng để xem chi tiết.</EmptyState>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}

function SessionDetail({ session, onClose }) {
  const [type, setType] = useState('')
  const [events, setEvents] = useState(null)
  const [timeline, setTimeline] = useState(null)
  const [timelineError, setTimelineError] = useState(null)
  const [error, setError] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    let cancelled = false
    setLoading(true)
    setError(null)
    eventsApi
      .list({ session_id: session.id, limit: 500, ...(type ? { type } : {}) })
      .then((d) => !cancelled && setEvents(d))
      .catch((err) => !cancelled && setError(errorMessage(err, 'Không tải được danh sách cảnh báo')))
      .finally(() => !cancelled && setLoading(false))
    return () => {
      cancelled = true
    }
  }, [session.id, type])

  useEffect(() => {
    let cancelled = false
    setTimeline(null)
    setTimelineError(null)
    statsApi
      .timeline({ session_id: session.id })
      .then((d) => !cancelled && setTimeline(d.points))
      .catch((err) => !cancelled && setTimelineError(errorMessage(err, 'Không tải được biểu đồ phiên')))
    return () => {
      cancelled = true
    }
  }, [session.id])

  const st = session.stats?.state_seconds ?? {}
  const total = Object.values(st).reduce((a, b) => a + b, 0)

  return (
    <div className="card p-5">
      <div className="flex items-start justify-between gap-3">
        <div>
          <h3 className="font-semibold text-white">Phiên #{session.id}{session.user_name ? ` · ${session.user_name}` : ''}</h3>
          <p className="mt-0.5 text-xs text-slate-400">
            {formatDateTime(session.started_at)} → {session.ended_at ? formatDateTime(session.ended_at) : 'đang chạy'}
          </p>
        </div>
        <button type="button" className="text-slate-400 hover:text-slate-100" onClick={onClose} aria-label="Đóng">
          <X className="h-5 w-5" />
        </button>
      </div>

      <div className="mt-4 grid grid-cols-3 gap-3 text-sm">
        <div className="rounded-xl bg-slate-950/60 p-3">
          <p className="text-xs text-slate-500">Thời lượng</p>
          <p className="font-medium text-slate-100">{formatDuration(session.duration_seconds)}</p>
        </div>
        <div className="rounded-xl bg-slate-950/60 p-3">
          <p className="text-xs text-slate-500">Tỉnh táo</p>
          <p className="font-medium text-emerald-300">{total ? `${Math.round((100 * (st.tinh_tao ?? 0)) / total)}%` : '—'}</p>
        </div>
        <div className="rounded-xl bg-slate-950/60 p-3">
          <p className="text-xs text-slate-500">FPS TB</p>
          <p className="font-medium text-slate-100">{session.stats?.avg_fps ?? '—'}</p>
        </div>
      </div>

      <div className="mt-5">
        <p className="text-xs font-medium uppercase tracking-wide text-slate-500">Cảnh báo theo phút</p>
        <div className="mt-2 h-48">
          {timelineError ? (
            <p className="text-sm text-slate-500">{timelineError}</p>
          ) : timeline ? (
            <EventsStackedBar points={timeline} />
          ) : (
            <div className="flex h-full items-center justify-center"><Spinner /></div>
          )}
        </div>
      </div>

      <div className="mt-5 flex items-center justify-between gap-2">
        <p className="text-xs font-medium uppercase tracking-wide text-slate-500">
          Danh sách cảnh báo{events ? ` (${events.total})` : ''}
        </p>
        <select className="input w-auto py-1.5 text-xs" value={type} onChange={(e) => setType(e.target.value)} aria-label="Lọc loại">
          <option value="">Tất cả loại</option>
          {EVENT_TYPES.map((t) => (
            <option key={t} value={t}>{EVENT_META[t].label}</option>
          ))}
        </select>
      </div>
      <ErrorBox className="mt-3">{error}</ErrorBox>
      <div className="mt-3 max-h-80 overflow-y-auto rounded-xl border border-slate-800">
        {loading && !events ? (
          <div className="flex justify-center py-8"><Spinner /></div>
        ) : events?.items.length ? (
          <table className="w-full text-sm">
            <tbody className="divide-y divide-slate-800">
              {events.items.map((e) => (
                <tr key={e.id}>
                  <td className="whitespace-nowrap px-3 py-2 font-mono text-xs text-slate-400">
                    {new Date(e.timestamp).toLocaleTimeString('vi-VN', { hour12: false })}
                  </td>
                  <td className="px-3 py-2">
                    <span className="flex items-center gap-2 text-slate-200">
                      <span className="h-2.5 w-2.5 rounded-full" style={{ background: EVENT_META[e.type].color }} />
                      {EVENT_META[e.type].label}
                    </span>
                  </td>
                  <td className="px-3 py-2"><Badge tone={e.level >= 2 ? 'rose' : 'amber'}>Mức {e.level}</Badge></td>
                  <td className="px-3 py-2 text-right font-mono text-xs text-slate-400">
                    {e.score != null ? `${Math.round(e.score * 100)}%` : '—'}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        ) : (
          <p className="py-8 text-center text-sm text-slate-500">Không có cảnh báo nào.</p>
        )}
      </div>
    </div>
  )
}

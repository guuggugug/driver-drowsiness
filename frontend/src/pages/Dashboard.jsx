import { Activity, AlertOctagon, BellRing, RefreshCw, Target } from 'lucide-react'
import { useCallback, useEffect, useState } from 'react'
import { ChartCard, EventsPieChart, EventsStackedBar, EventsTypeBar, KpiCard, TrendAreaChart } from '../components/Charts'
import { ErrorBox, PageHeader, Spinner } from '../components/ui'
import { useAuth } from '../context/AuthContext'
import { errorMessage, statsApi, usersApi } from '../services/api'
import { formatDuration } from '../utils/constants'

const RANGES = [
  { days: 1, label: '24 giờ', bucket: 'hour' },
  { days: 7, label: '7 ngày', bucket: 'day' },
  { days: 30, label: '30 ngày', bucket: 'day' },
]

export default function Dashboard() {
  const { isAdmin } = useAuth()
  const [range, setRange] = useState(RANGES[1])
  const [userId, setUserId] = useState('')
  const [drivers, setDrivers] = useState([])
  const [summary, setSummary] = useState(null)
  const [timeline, setTimeline] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    if (!isAdmin) return
    usersApi.list().then(setDrivers).catch((err) => setError(errorMessage(err)))
  }, [isAdmin])

  const load = useCallback(async () => {
    setLoading(true)
    setError(null)
    const params = { days: range.days, ...(userId ? { user_id: userId } : {}) }
    try {
      const [s, t] = await Promise.all([statsApi.summary(params), statsApi.timeline({ ...params, bucket: range.bucket })])
      setSummary(s)
      setTimeline(t)
    } catch (err) {
      setError(errorMessage(err, 'Không tải được thống kê'))
    } finally {
      setLoading(false)
    }
  }, [range, userId])

  useEffect(() => {
    load()
  }, [load])

  const pct = (v) => (v == null ? '—' : `${(v * 100).toFixed(1)}%`)
  const points = timeline?.points ?? []

  return (
    <div>
      <PageHeader
        title="Thống kê & Biểu đồ"
        subtitle="Tổng hợp từ các phiên giám sát đã lưu trong PostgreSQL"
        actions={
          <>
            {isAdmin && (
              <select className="input w-auto py-2" value={userId} onChange={(e) => setUserId(e.target.value)} aria-label="Chọn tài xế">
                <option value="">Tất cả tài xế</option>
                {drivers.map((d) => (
                  <option key={d.id} value={d.id}>{d.name}</option>
                ))}
              </select>
            )}
            <div className="flex rounded-xl border border-slate-700 bg-slate-900 p-1">
              {RANGES.map((r) => (
                <button
                  key={r.days}
                  type="button"
                  onClick={() => setRange(r)}
                  className={`rounded-lg px-3 py-1.5 text-sm font-medium transition ${
                    r.days === range.days ? 'bg-sky-500 text-slate-950' : 'text-slate-400 hover:text-slate-100'
                  }`}
                >
                  {r.label}
                </button>
              ))}
            </div>
            <button type="button" className="btn-secondary px-2.5" onClick={load} disabled={loading} aria-label="Tải lại">
              {loading ? <Spinner className="h-4 w-4" /> : <RefreshCw className="h-4 w-4" />}
            </button>
          </>
        }
      />

      <ErrorBox className="mb-6">{error}</ErrorBox>

      {!summary && loading ? (
        <div className="flex items-center justify-center gap-3 py-24 text-slate-400"><Spinner /> Đang tải thống kê...</div>
      ) : summary ? (
        <div className={`space-y-6 transition-opacity ${loading ? 'opacity-60' : ''}`}>
          <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
            <KpiCard
              icon={Activity}
              label="Tổng số phiên"
              value={summary.total_sessions}
              hint={`${formatDuration(summary.monitored_seconds)} giám sát${summary.active_sessions ? ` · ${summary.active_sessions} đang chạy` : ''}`}
            />
            <KpiCard
              icon={BellRing}
              tone="amber"
              label="Tổng số cảnh báo"
              value={summary.total_events}
              hint={summary.events_per_hour != null ? `${summary.events_per_hour} cảnh báo / giờ` : undefined}
            />
            <KpiCard
              icon={AlertOctagon}
              tone="rose"
              label="Buồn ngủ mức nguy hiểm"
              value={summary.drowsy_danger_events}
              hint={`Thời gian buồn ngủ: ${pct(summary.drowsy_rate)}`}
            />
            <KpiCard
              icon={Target}
              tone="emerald"
              label="Tỉ lệ tập trung"
              value={pct(summary.focus_rate)}
              hint={`Sao nhãng: ${pct(summary.distracted_rate)}`}
            />
          </div>

          <ChartCard
            title="Diễn biến buồn ngủ & sao nhãng"
            subtitle={`Tỉ lệ thời gian theo ${range.bucket === 'hour' ? 'giờ' : 'ngày'} (trục trái) và số lần buồn ngủ nguy hiểm (trục phải)`}
          >
            <TrendAreaChart points={points} />
          </ChartCard>

          <div className="grid gap-6 lg:grid-cols-5">
            <ChartCard className="lg:col-span-3" title="Số cảnh báo theo thời gian" subtitle="Xếp chồng theo loại cảnh báo">
              <EventsStackedBar points={points} />
            </ChartCard>
            <ChartCard className="lg:col-span-2" title="Phân bố loại cảnh báo">
              <EventsPieChart data={summary.events_by_type} />
            </ChartCard>
          </div>

          <ChartCard title="Tổng cảnh báo theo loại">
            <EventsTypeBar data={summary.events_by_type} />
          </ChartCard>
        </div>
      ) : null}
    </div>
  )
}

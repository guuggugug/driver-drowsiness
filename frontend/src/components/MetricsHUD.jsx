// Thanh chi so real-time (gia tri da lam muot tu Detector.disp_n phia server)
const METRICS = [
  { key: 'blink', label: 'Nhắm mắt (blink)', min: 0, max: 1, warn: 0.5, hint: '> 0.5 = mắt nhắm' },
  { key: 'jaw', label: 'Há miệng (jaw)', min: 0, max: 1, warn: 0.38, hint: '> 0.38 = há to' },
  { key: 'mar', label: 'MAR', min: 0, max: 1, warn: 0.45, hint: '> 0.45 = mở dọc rõ' },
  { key: 'pitch', label: 'Pitch (gật đầu)', min: -0.4, max: 0.4, warn: -0.13, warnBelow: true, hint: '< -0.13 = cúi đầu' },
  { key: 'yaw_deg', label: 'Yaw (quay đầu, độ)', min: -60, max: 60, warn: 25, abs: true, hint: '|yaw| > 25° = quay mặt' },
]

function Bar({ m, value }) {
  const v = value ?? null
  const centered = m.min < 0
  const pct = v == null ? 0 : Math.max(0, Math.min(1, (v - m.min) / (m.max - m.min)))
  const bad = v != null && (m.abs ? Math.abs(v) > m.warn : m.warnBelow ? v < m.warn : v > m.warn)
  const color = bad ? 'bg-rose-400' : 'bg-sky-400'
  return (
    <div>
      <div className="mb-1 flex items-baseline justify-between text-xs">
        <span className="text-slate-400" title={m.hint}>{m.label}</span>
        <span className={`font-mono tabular-nums ${bad ? 'text-rose-300' : 'text-slate-200'}`}>
          {v == null ? '—' : m.key === 'yaw_deg' ? `${v > 0 ? '+' : ''}${v.toFixed(1)}°` : v.toFixed(2)}
        </span>
      </div>
      <div className="relative h-2 overflow-hidden rounded-full bg-slate-800">
        {centered ? (
          <div
            className={`absolute top-0 h-full ${color}`}
            style={{ left: `${Math.min(pct, 0.5) * 100}%`, width: `${Math.abs(pct - 0.5) * 100}%` }}
          />
        ) : (
          <div className={`h-full ${color} transition-[width] duration-150`} style={{ width: `${pct * 100}%` }} />
        )}
        {centered && <div className="absolute left-1/2 top-0 h-full w-px bg-slate-500" />}
      </div>
    </div>
  )
}

export default function MetricsHUD({ metrics, fps, latency }) {
  return (
    <div className="card p-4">
      <div className="mb-3 flex items-center justify-between">
        <h3 className="text-sm font-semibold text-slate-200">Chỉ số real-time</h3>
        <span className="font-mono text-xs text-slate-500">
          {fps != null ? `${fps.toFixed(0)} FPS` : '— FPS'} · {latency != null ? `${latency} ms` : '— ms'}
        </span>
      </div>
      <div className="space-y-3">
        {METRICS.map((m) => (
          <Bar key={m.key} m={m} value={metrics?.[m.key]} />
        ))}
      </div>
      {metrics && (
        <p className="mt-3 font-mono text-[11px] text-slate-500">
          EAR={metrics.ear?.toFixed(3)} · EAR chuẩn hoá={metrics.ear_norm?.toFixed(2)} · roll={metrics.roll_deg?.toFixed(1)}°
        </p>
      )}
    </div>
  )
}

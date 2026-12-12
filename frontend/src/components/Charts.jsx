import {
  Area, Bar, BarChart, CartesianGrid, Cell, ComposedChart, Legend, Line, Pie, PieChart,
  ResponsiveContainer, Tooltip, XAxis, YAxis,
} from 'recharts'
import { EVENT_META, EVENT_TYPES } from '../utils/constants'

const AXIS = { stroke: '#64748b', fontSize: 12, tickLine: false }
const GRID = <CartesianGrid strokeDasharray="3 3" stroke="#1e293b" vertical={false} />
const TOOLTIP = {
  contentStyle: { background: '#0f172a', border: '1px solid #334155', borderRadius: 12, color: '#e2e8f0' },
  labelStyle: { color: '#94a3b8' },
}

export function KpiCard({ icon: Icon, label, value, hint, tone = 'sky' }) {
  const tones = { sky: 'text-sky-300 bg-sky-500/15', rose: 'text-rose-300 bg-rose-500/15',
    amber: 'text-amber-300 bg-amber-500/15', emerald: 'text-emerald-300 bg-emerald-500/15' }
  return (
    <div className="card flex items-start gap-4 p-5">
      <div className={`flex h-11 w-11 shrink-0 items-center justify-center rounded-xl ${tones[tone]}`}>
        <Icon className="h-5 w-5" />
      </div>
      <div className="min-w-0">
        <p className="text-sm text-slate-400">{label}</p>
        <p className="mt-1 text-2xl font-semibold tabular-nums text-white">{value}</p>
        {hint && <p className="mt-1 text-xs text-slate-500">{hint}</p>}
      </div>
    </div>
  )
}

export function ChartCard({ title, subtitle, children, className = '' }) {
  return (
    <div className={`card p-5 ${className}`}>
      <h3 className="text-sm font-semibold text-slate-200">{title}</h3>
      {subtitle && <p className="mt-0.5 text-xs text-slate-500">{subtitle}</p>}
      <div className="mt-4 h-72">{children}</div>
    </div>
  )
}

/** Dien bien ti le thoi gian buon ngu / sao nhang (%) + so canh bao nguy hiem. */
export function TrendAreaChart({ points }) {
  return (
    <ResponsiveContainer width="100%" height="100%">
      <ComposedChart data={points} margin={{ top: 5, right: 10, left: -10, bottom: 0 }}>
        <defs>
          <linearGradient id="gDrowsy" x1="0" y1="0" x2="0" y2="1">
            <stop offset="5%" stopColor="#f43f5e" stopOpacity={0.5} />
            <stop offset="95%" stopColor="#f43f5e" stopOpacity={0} />
          </linearGradient>
          <linearGradient id="gDistract" x1="0" y1="0" x2="0" y2="1">
            <stop offset="5%" stopColor="#38bdf8" stopOpacity={0.45} />
            <stop offset="95%" stopColor="#38bdf8" stopOpacity={0} />
          </linearGradient>
        </defs>
        {GRID}
        <XAxis dataKey="label" {...AXIS} minTickGap={20} />
        <YAxis yAxisId="pct" {...AXIS} unit="%" />
        <YAxis yAxisId="n" orientation="right" {...AXIS} allowDecimals={false} />
        <Tooltip {...TOOLTIP} formatter={(v, name) => (v == null ? '—' : name.includes('%') ? `${v}%` : v)} />
        <Legend wrapperStyle={{ fontSize: 12 }} />
        <Area yAxisId="pct" type="monotone" dataKey="drowsy_pct" name="Buồn ngủ (% thời gian)" stroke="#f43f5e" fill="url(#gDrowsy)" connectNulls />
        <Area yAxisId="pct" type="monotone" dataKey="distracted_pct" name="Sao nhãng (% thời gian)" stroke="#38bdf8" fill="url(#gDistract)" connectNulls />
        <Line yAxisId="n" type="monotone" dataKey="drowsy_danger" name="Buồn ngủ mức nguy hiểm (lần)" stroke="#fbbf24" dot={false} />
      </ComposedChart>
    </ResponsiveContainer>
  )
}

/** So canh bao tung loai theo thoi gian (cot xep chong). */
export function EventsStackedBar({ points }) {
  return (
    <ResponsiveContainer width="100%" height="100%">
      <BarChart data={points} margin={{ top: 5, right: 10, left: -20, bottom: 0 }}>
        {GRID}
        <XAxis dataKey="label" {...AXIS} minTickGap={20} />
        <YAxis {...AXIS} allowDecimals={false} />
        <Tooltip {...TOOLTIP} cursor={{ fill: 'rgba(148,163,184,0.08)' }} />
        <Legend wrapperStyle={{ fontSize: 12 }} />
        {EVENT_TYPES.map((t) => (
          <Bar key={t} dataKey={t} stackId="ev" name={EVENT_META[t].label} fill={EVENT_META[t].color} radius={t === 'no_face' ? [4, 4, 0, 0] : 0} />
        ))}
      </BarChart>
    </ResponsiveContainer>
  )
}

/** Phan bo cac loai canh bao. */
export function EventsPieChart({ data }) {
  const rows = data.filter((d) => d.count > 0).map((d) => ({ ...d, name: EVENT_META[d.type].label }))
  if (!rows.length) {
    return <div className="flex h-full items-center justify-center text-sm text-slate-500">Chưa có cảnh báo nào</div>
  }
  return (
    <ResponsiveContainer width="100%" height="100%">
      <PieChart>
        <Pie data={rows} dataKey="count" nameKey="name" innerRadius="55%" outerRadius="80%" paddingAngle={3} stroke="none"
          label={({ percent }) => `${Math.round(percent * 100)}%`}>
          {rows.map((r) => (
            <Cell key={r.type} fill={EVENT_META[r.type].color} />
          ))}
        </Pie>
        <Tooltip {...TOOLTIP} />
        <Legend wrapperStyle={{ fontSize: 12 }} />
      </PieChart>
    </ResponsiveContainer>
  )
}

/** Tong canh bao theo loai (cot ngang). */
export function EventsTypeBar({ data }) {
  const rows = data.map((d) => ({ ...d, name: EVENT_META[d.type].label }))
  return (
    <ResponsiveContainer width="100%" height="100%">
      <BarChart data={rows} layout="vertical" margin={{ top: 5, right: 20, left: 20, bottom: 0 }}>
        <CartesianGrid strokeDasharray="3 3" stroke="#1e293b" horizontal={false} />
        <XAxis type="number" {...AXIS} allowDecimals={false} />
        <YAxis type="category" dataKey="name" {...AXIS} width={110} />
        <Tooltip {...TOOLTIP} cursor={{ fill: 'rgba(148,163,184,0.08)' }} />
        <Bar dataKey="count" name="Số lần" radius={[0, 6, 6, 0]}>
          {rows.map((r) => (
            <Cell key={r.type} fill={EVENT_META[r.type].color} />
          ))}
        </Bar>
      </BarChart>
    </ResponsiveContainer>
  )
}

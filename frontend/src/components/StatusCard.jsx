import { Activity, EyeOff, Frown, MoveHorizontal, ScanFace } from 'lucide-react'
import { STATES, TONE_CLASSES } from '../utils/constants'

const ICONS = { tinh_tao: Activity, buon_ngu: EyeOff, ngap: Frown, nhin_cho_khac: MoveHorizontal, khong_thay_mat: ScanFace }

/** The trang thai lon: Tinh tao / Buon ngu / Dang ngap / Nhin cho khac / Khong thay mat. */
export default function StatusCard({ status, confidence, level }) {
  const meta = STATES[status] ?? { label: 'Chưa có dữ liệu', tone: 'slate' }
  const Icon = ICONS[status] ?? Activity
  return (
    <div className={`card flex items-center gap-4 border p-4 ${TONE_CLASSES[meta.tone]}`}>
      <div className="flex h-12 w-12 shrink-0 items-center justify-center rounded-xl bg-black/20">
        <Icon className="h-6 w-6" />
      </div>
      <div className="min-w-0 flex-1">
        <p className="text-xs uppercase tracking-wide opacity-70">Trạng thái</p>
        <p className="truncate text-xl font-semibold">{meta.label}</p>
      </div>
      <div className="text-right">
        <p className="text-xs opacity-70">Độ tin cậy</p>
        <p className="font-mono text-lg tabular-nums">{confidence != null ? `${Math.round(confidence * 100)}%` : '—'}</p>
        {level > 0 && <p className="text-xs font-semibold">Mức {level}</p>}
      </div>
    </div>
  )
}

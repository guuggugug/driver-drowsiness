import { AlertOctagon, TriangleAlert } from 'lucide-react'
import { alertMessage } from '../utils/constants'

/** Dai canh bao phu day khung camera (cam = muc 1, do = muc 2). */
export default function AlertBanner({ level, type }) {
  if (!level) return null
  const { title } = alertMessage(type, level)
  const danger = level >= 2
  const Icon = danger ? AlertOctagon : TriangleAlert
  return (
    <div
      role="alert"
      className={`absolute inset-x-0 bottom-0 flex items-center gap-3 px-4 py-3 text-base font-bold text-white backdrop-blur-sm sm:text-lg ${
        danger ? 'bg-rose-600/85' : 'bg-orange-500/85'
      }`}
    >
      <Icon className={`h-6 w-6 shrink-0 ${danger ? 'animate-pulse' : ''}`} />
      {title}
    </div>
  )
}

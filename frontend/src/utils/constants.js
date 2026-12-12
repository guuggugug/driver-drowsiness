// Trang thai tra ve tu backend (core/pipeline.py STATE_KEYS)
export const STATES = {
  tinh_tao: { label: 'Tỉnh táo', tone: 'emerald' },
  buon_ngu: { label: 'Buồn ngủ', tone: 'rose' },
  ngap: { label: 'Đang ngáp', tone: 'amber' },
  nhin_cho_khac: { label: 'Nhìn chỗ khác', tone: 'sky' },
  khong_thay_mat: { label: 'Không thấy mặt', tone: 'slate' },
}

// Loai su kien canh bao (bang events.type)
export const EVENT_TYPES = ['drowsy', 'yawn', 'distracted', 'no_face']
export const EVENT_META = {
  drowsy: { label: 'Buồn ngủ', color: '#f43f5e' },
  yawn: { label: 'Ngáp', color: '#f59e0b' },
  distracted: { label: 'Sao nhãng', color: '#38bdf8' },
  no_face: { label: 'Không thấy mặt', color: '#94a3b8' },
}

// Noi dung canh bao giong app.py ban desktop
export function alertMessage(type, level) {
  if (type === 'yawn') return { title: 'CẢNH BÁO: BẠN ĐANG NGÁP — HÃY NGHỈ NGƠI!', speech: 'Bạn đang ngáp. Hãy nghỉ ngơi!' }
  if (type === 'distracted') return { title: 'HÃY NHÌN VỀ PHÍA TRƯỚC!', speech: 'Hãy nhìn về phía trước!' }
  if (type === 'no_face') return { title: 'KHÔNG THẤY KHUÔN MẶT', speech: 'Không thấy khuôn mặt.' }
  if (level >= 2) return { title: 'NGUY HIỂM! HÃY NGHỈ NGƠI NGAY!', speech: 'Nguy hiểm! Mắt nhắm quá lâu. Hãy nghỉ ngơi ngay!' }
  return { title: 'CẢNH BÁO: BẠN ĐANG BUỒN NGỦ!', speech: 'Cảnh báo! Bạn đang buồn ngủ. Hãy tỉnh táo!' }
}

export const TONE_CLASSES = {
  emerald: 'border-emerald-500/40 bg-emerald-500/10 text-emerald-300',
  rose: 'border-rose-500/50 bg-rose-500/15 text-rose-300',
  amber: 'border-amber-500/50 bg-amber-500/15 text-amber-300',
  sky: 'border-sky-500/40 bg-sky-500/10 text-sky-300',
  slate: 'border-slate-600 bg-slate-800/60 text-slate-300',
}

export function formatDuration(seconds) {
  if (seconds == null) return '—'
  const s = Math.round(seconds)
  const h = Math.floor(s / 3600)
  const m = Math.floor((s % 3600) / 60)
  const r = s % 60
  if (h) return `${h} giờ ${m} phút`
  if (m) return `${m} phút ${r} giây`
  return `${r} giây`
}

export function formatDateTime(iso) {
  if (!iso) return '—'
  return new Date(iso).toLocaleString('vi-VN', { hour12: false })
}

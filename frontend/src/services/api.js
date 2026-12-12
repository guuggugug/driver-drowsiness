import axios from 'axios'

// De trong = cung origin (dev: Vite proxy /api -> FastAPI)
export const API_URL = (import.meta.env.VITE_API_URL || '').replace(/\/$/, '')
export const TOKEN_KEY = 'driver_monitor_token'

export const getToken = () => localStorage.getItem(TOKEN_KEY)

const api = axios.create({ baseURL: `${API_URL}/api`, timeout: 60000 })

// Tu dong gan Authorization: Bearer <token> vao moi request
api.interceptors.request.use((config) => {
  const token = getToken()
  if (token) config.headers.Authorization = `Bearer ${token}`
  return config
})

// 401 -> goi handler do AuthContext dang ky (logout + chuyen ve /login)
let onUnauthorized = null
export function setUnauthorizedHandler(fn) {
  onUnauthorized = fn
}

api.interceptors.response.use(
  (res) => res,
  (error) => {
    const status = error.response?.status
    const isAuthCall = error.config?.url?.startsWith('/auth/login') || error.config?.url?.startsWith('/auth/register')
    if (status === 401 && !isAuthCall && onUnauthorized) onUnauthorized()
    return Promise.reject(error)
  },
)

/** Thong bao loi de hien thi cho nguoi dung (FastAPI tra {detail: string | [{msg}]}). */
export function errorMessage(err, fallback = 'Đã xảy ra lỗi, vui lòng thử lại') {
  if (!err.response) {
    return err.code === 'ECONNABORTED'
      ? 'Máy chủ phản hồi quá lâu, vui lòng thử lại'
      : 'Không kết nối được máy chủ. Kiểm tra backend đã chạy chưa.'
  }
  const d = err.response.data?.detail
  if (typeof d === 'string') return d
  if (Array.isArray(d) && d.length) return d.map((x) => (x.msg || '').replace(/^Value error, /, '')).join('; ')
  return fallback
}

/** URL WebSocket giam sat (cung host voi trang, hoac theo VITE_API_URL). */
export function monitorSocketUrl(token) {
  const base = API_URL || window.location.origin
  return `${base.replace(/^http/, 'ws')}/ws/monitor?token=${encodeURIComponent(token)}`
}

export const authApi = {
  login: (email, password) => api.post('/auth/login', { email, password }).then((r) => r.data),
  register: (name, email, password) => api.post('/auth/register', { name, email, password }).then((r) => r.data),
  me: () => api.get('/auth/me').then((r) => r.data),
}

export const usersApi = {
  list: () => api.get('/users').then((r) => r.data),
  enroll: (name, images, replace = true) =>
    api.post(`/users/${encodeURIComponent(name)}/enroll`, { images, replace }, { timeout: 120000 }).then((r) => r.data),
  calibrate: (name, images) =>
    api.post(`/users/${encodeURIComponent(name)}/calibrate`, { images }, { timeout: 120000 }).then((r) => r.data),
}

export const sessionsApi = {
  list: (params) => api.get('/sessions', { params }).then((r) => r.data),
  get: (id) => api.get(`/sessions/${id}`).then((r) => r.data),
}

export const eventsApi = {
  list: (params) => api.get('/events', { params }).then((r) => r.data),
}

export const statsApi = {
  summary: (params) => api.get('/stats/summary', { params }).then((r) => r.data),
  timeline: (params) => api.get('/stats/timeline', { params }).then((r) => r.data),
}

export default api

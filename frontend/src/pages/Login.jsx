import { LogIn } from 'lucide-react'
import { useState } from 'react'
import { Link, useLocation } from 'react-router-dom'
import { AuthCard, PasswordInput } from '../components/AuthCard'
import { ErrorBox, Spinner } from '../components/ui'
import { useAuth } from '../context/AuthContext'
import { errorMessage } from '../services/api'

export default function Login() {
  const { login } = useAuth()
  const location = useLocation()
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState(null)
  const [busy, setBusy] = useState(false)
  const notice = location.state?.message

  const submit = async (e) => {
    e.preventDefault()
    setError(null)
    if (!email.trim() || !password) {
      setError('Vui lòng nhập email và mật khẩu.')
      return
    }
    setBusy(true)
    try {
      // Thanh cong -> AuthContext chuyen sang 'authenticated', GuestOnly tu dieu huong
      await login(email.trim(), password)
    } catch (err) {
      setError(err.response?.status === 401 ? 'Email hoặc mật khẩu không đúng.' : errorMessage(err))
      setBusy(false)
    }
  }

  return (
    <AuthCard
      title="Đăng nhập"
      subtitle="Hệ thống giám sát buồn ngủ tài xế"
      footer={
        <>
          Chưa có tài khoản?{' '}
          <Link to="/register" state={location.state} className="font-medium text-sky-400 hover:text-sky-300">
            Đăng ký ngay
          </Link>
        </>
      }
    >
      <form onSubmit={submit} className="space-y-4" noValidate>
        {notice && !error && (
          <div className="rounded-xl border border-amber-500/40 bg-amber-500/10 px-3 py-2.5 text-sm text-amber-200">{notice}</div>
        )}
        <ErrorBox>{error}</ErrorBox>
        <div>
          <label htmlFor="email" className="label">Email</label>
          <input
            id="email"
            type="email"
            className="input"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            autoComplete="email"
            placeholder="ban@example.com"
            autoFocus
            required
          />
        </div>
        <div>
          <label htmlFor="password" className="label">Mật khẩu</label>
          <PasswordInput
            id="password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            autoComplete="current-password"
            placeholder="••••••"
          />
        </div>
        <button type="submit" className="btn-primary w-full py-2.5" disabled={busy}>
          {busy ? <Spinner className="h-4 w-4" /> : <LogIn className="h-4 w-4" />}
          {busy ? 'Đang đăng nhập...' : 'Đăng nhập'}
        </button>
      </form>
    </AuthCard>
  )
}

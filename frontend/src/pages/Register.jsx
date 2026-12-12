import { UserPlus } from 'lucide-react'
import { useState } from 'react'
import { Link, useLocation } from 'react-router-dom'
import { AuthCard, PasswordInput } from '../components/AuthCard'
import { ErrorBox, Spinner } from '../components/ui'
import { useAuth } from '../context/AuthContext'
import { errorMessage } from '../services/api'

const MIN_PASSWORD = 6
const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/

function validate({ name, email, password, confirm }) {
  const errs = {}
  if (name.trim().length < 2) errs.name = 'Tên tài xế cần ít nhất 2 ký tự.'
  if (!EMAIL_RE.test(email.trim())) errs.email = 'Email không hợp lệ.'
  if (password.length < MIN_PASSWORD) errs.password = `Mật khẩu cần ít nhất ${MIN_PASSWORD} ký tự.`
  if (confirm !== password) errs.confirm = 'Mật khẩu xác nhận không khớp.'
  return errs
}

export default function Register() {
  const { register } = useAuth()
  const location = useLocation()
  const [form, setForm] = useState({ name: '', email: '', password: '', confirm: '' })
  const [touched, setTouched] = useState(false)
  const [error, setError] = useState(null)
  const [busy, setBusy] = useState(false)

  const errs = validate(form)
  const show = (k) => touched && errs[k]
  const set = (k) => (e) => setForm((f) => ({ ...f, [k]: e.target.value }))

  const submit = async (e) => {
    e.preventDefault()
    setTouched(true)
    setError(null)
    if (Object.keys(errs).length) return
    setBusy(true)
    try {
      // Dang ky thanh cong -> server tra token -> tu dong dang nhap
      await register(form.name.trim(), form.email.trim(), form.password)
    } catch (err) {
      setError(errorMessage(err))
      setBusy(false)
    }
  }

  const fieldError = (k) => show(k) && <p className="mt-1 text-xs text-rose-300">{errs[k]}</p>

  return (
    <AuthCard
      title="Tạo tài khoản tài xế"
      subtitle="Sau khi đăng ký, hãy đăng ký khuôn mặt và hiệu chỉnh để giám sát chính xác hơn"
      footer={
        <>
          Đã có tài khoản?{' '}
          <Link to="/login" state={location.state} className="font-medium text-sky-400 hover:text-sky-300">
            Đăng nhập
          </Link>
        </>
      }
    >
      <form onSubmit={submit} className="space-y-4" noValidate>
        <ErrorBox>{error}</ErrorBox>
        <div>
          <label htmlFor="name" className="label">Tên tài xế</label>
          <input id="name" className="input" value={form.name} onChange={set('name')} autoComplete="name"
            placeholder="Nguyễn Văn A" autoFocus required aria-invalid={!!show('name') || undefined} />
          {fieldError('name')}
        </div>
        <div>
          <label htmlFor="email" className="label">Email</label>
          <input id="email" type="email" className="input" value={form.email} onChange={set('email')}
            autoComplete="email" placeholder="ban@example.com" required aria-invalid={!!show('email') || undefined} />
          {fieldError('email')}
        </div>
        <div>
          <label htmlFor="password" className="label">Mật khẩu</label>
          <PasswordInput id="password" value={form.password} onChange={set('password')} autoComplete="new-password"
            placeholder={`Ít nhất ${MIN_PASSWORD} ký tự`} invalid={!!show('password')} />
          {fieldError('password')}
        </div>
        <div>
          <label htmlFor="confirm" className="label">Xác nhận mật khẩu</label>
          <PasswordInput id="confirm" value={form.confirm} onChange={set('confirm')} autoComplete="new-password"
            placeholder="Nhập lại mật khẩu" invalid={!!show('confirm')} />
          {fieldError('confirm')}
        </div>
        <button type="submit" className="btn-primary w-full py-2.5" disabled={busy}>
          {busy ? <Spinner className="h-4 w-4" /> : <UserPlus className="h-4 w-4" />}
          {busy ? 'Đang tạo tài khoản...' : 'Đăng ký'}
        </button>
      </form>
    </AuthCard>
  )
}

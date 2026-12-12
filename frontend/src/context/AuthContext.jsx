import { createContext, useCallback, useContext, useEffect, useMemo, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { TOKEN_KEY, authApi, getToken, setUnauthorizedHandler } from '../services/api'

const AuthContext = createContext(null)

export function AuthProvider({ children }) {
  const navigate = useNavigate()
  const [token, setToken] = useState(() => getToken())
  const [user, setUser] = useState(null)
  // 'loading' khi co token nhung chua xac minh voi /auth/me
  const [status, setStatus] = useState(() => (getToken() ? 'loading' : 'anonymous'))

  const saveSession = useCallback((data) => {
    localStorage.setItem(TOKEN_KEY, data.access_token)
    setToken(data.access_token)
    setUser(data.user)
    setStatus('authenticated')
  }, [])

  const logout = useCallback(
    (reason) => {
      localStorage.removeItem(TOKEN_KEY)
      setToken(null)
      setUser(null)
      setStatus('anonymous')
      navigate('/login', { replace: true, state: reason ? { message: reason } : undefined })
    },
    [navigate],
  )

  const login = useCallback(async (email, password) => saveSession(await authApi.login(email, password)), [saveSession])

  const register = useCallback(
    async (name, email, password) => saveSession(await authApi.register(name, email, password)),
    [saveSession],
  )

  /** Cap nhat lai thong tin user (sau khi hieu chinh / dang ky khuon mat). */
  const refreshUser = useCallback(async () => {
    const me = await authApi.me()
    setUser(me)
    return me
  }, [])

  // Moi response 401 tu API -> dang xuat
  useEffect(() => {
    setUnauthorizedHandler(() => logout('Phiên đăng nhập đã hết hạn, vui lòng đăng nhập lại.'))
    return () => setUnauthorizedHandler(null)
  }, [logout])

  // Xac minh token da luu khi mo lai trang
  useEffect(() => {
    if (!token || user) return
    let cancelled = false
    authApi
      .me()
      .then((me) => {
        if (!cancelled) {
          setUser(me)
          setStatus('authenticated')
        }
      })
      .catch(() => {
        // 401 da duoc interceptor xu ly; loi mang -> van cho ve trang dang nhap
        if (!cancelled) {
          localStorage.removeItem(TOKEN_KEY)
          setToken(null)
          setStatus('anonymous')
        }
      })
    return () => {
      cancelled = true
    }
  }, [token, user])

  const value = useMemo(
    () => ({ user, token, status, isAdmin: user?.role === 'admin', login, register, logout, refreshUser }),
    [user, token, status, login, register, logout, refreshUser],
  )
  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>
}

export function useAuth() {
  const ctx = useContext(AuthContext)
  if (!ctx) throw new Error('useAuth phai dung ben trong <AuthProvider>')
  return ctx
}

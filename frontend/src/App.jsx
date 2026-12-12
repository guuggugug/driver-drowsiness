import { Navigate, Route, Routes, useLocation } from 'react-router-dom'
import Layout from './components/Layout'
import ProtectedRoute from './components/ProtectedRoute'
import { FullPageSpinner } from './components/ui'
import { useAuth } from './context/AuthContext'
import Dashboard from './pages/Dashboard'
import Enrollment from './pages/Enrollment'
import History from './pages/History'
import LiveMonitor from './pages/LiveMonitor'
import Login from './pages/Login'
import Register from './pages/Register'

/** Trang chi danh cho khach. Da dang nhap -> ve trang dinh vao truoc do (state.from) hoac /monitor. */
function GuestOnly({ children }) {
  const { status } = useAuth()
  const location = useLocation()
  if (status === 'loading') return <FullPageSpinner text="Đang xác thực..." />
  if (status === 'authenticated') return <Navigate to={location.state?.from || '/monitor'} replace />
  return children
}

export default function App() {
  return (
    <Routes>
      <Route path="/login" element={<GuestOnly><Login /></GuestOnly>} />
      <Route path="/register" element={<GuestOnly><Register /></GuestOnly>} />
      <Route element={<ProtectedRoute />}>
        <Route element={<Layout />}>
          <Route path="/monitor" element={<LiveMonitor />} />
          <Route path="/dashboard" element={<Dashboard />} />
          <Route path="/history" element={<History />} />
          <Route path="/enrollment" element={<Enrollment />} />
        </Route>
      </Route>
      <Route path="*" element={<Navigate to="/monitor" replace />} />
    </Routes>
  )
}

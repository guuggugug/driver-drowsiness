import { BarChart3, CheckCircle2, Eye, History, LogOut, Menu, ScanFace, ShieldCheck, TriangleAlert, X } from 'lucide-react'
import { useState } from 'react'
import { NavLink, Outlet } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'
import { Badge } from './ui'

const NAV = [
  { to: '/monitor', label: 'Giám sát trực tiếp', icon: Eye },
  { to: '/dashboard', label: 'Thống kê & Biểu đồ', icon: BarChart3 },
  { to: '/history', label: 'Lịch sử phiên', icon: History },
  { to: '/enrollment', label: 'Tài xế & Khuôn mặt', icon: ScanFace },
]

function CalibrationBadge({ user }) {
  return user?.is_calibrated ? (
    <Badge tone="emerald"><CheckCircle2 className="h-3 w-3" /> Đã hiệu chỉnh</Badge>
  ) : (
    <Badge tone="amber"><TriangleAlert className="h-3 w-3" /> Chưa hiệu chỉnh</Badge>
  )
}

function UserBox({ user, isAdmin, onLogout }) {
  return (
    <div className="rounded-xl border border-slate-800 bg-slate-950/60 p-3">
      <div className="flex items-center gap-3">
        <div className="flex h-9 w-9 shrink-0 items-center justify-center rounded-full bg-sky-500/20 font-semibold text-sky-300">
          {user?.name?.[0]?.toUpperCase() ?? '?'}
        </div>
        <div className="min-w-0">
          <p className="truncate text-sm font-medium text-white" title={user?.name}>{user?.name}</p>
          <p className="truncate text-xs text-slate-500" title={user?.email}>{user?.email}</p>
        </div>
      </div>
      <div className="mt-3 flex flex-wrap gap-1.5">
        <CalibrationBadge user={user} />
        {isAdmin && <Badge tone="violet"><ShieldCheck className="h-3 w-3" /> Admin</Badge>}
      </div>
      <button type="button" onClick={onLogout} className="btn-secondary mt-3 w-full">
        <LogOut className="h-4 w-4" /> Đăng xuất
      </button>
    </div>
  )
}

export default function Layout() {
  const { user, isAdmin, logout } = useAuth()
  const [open, setOpen] = useState(false)

  const nav = (
    <nav className="flex flex-col gap-1">
      {NAV.map(({ to, label, icon: Icon }) => (
        <NavLink
          key={to}
          to={to}
          onClick={() => setOpen(false)}
          className={({ isActive }) =>
            `flex items-center gap-3 rounded-xl px-3 py-2.5 text-sm font-medium transition ${
              isActive ? 'bg-sky-500/15 text-sky-300' : 'text-slate-400 hover:bg-slate-800 hover:text-slate-100'
            }`
          }
        >
          <Icon className="h-4 w-4" /> {label}
        </NavLink>
      ))}
    </nav>
  )

  const brand = (
    <div className="flex items-center gap-2.5">
      <div className="flex h-9 w-9 items-center justify-center rounded-xl bg-sky-500 text-slate-950">
        <Eye className="h-5 w-5" />
      </div>
      <div>
        <p className="text-sm font-semibold text-white">Driver Monitor</p>
        <p className="text-xs text-slate-500">Giám sát buồn ngủ tài xế</p>
      </div>
    </div>
  )

  return (
    <div className="min-h-screen bg-slate-950">
      {/* Sidebar (man hinh lon) */}
      <aside className="fixed inset-y-0 left-0 hidden w-64 flex-col justify-between border-r border-slate-800 bg-slate-900/60 p-4 lg:flex">
        <div className="space-y-8">
          {brand}
          {nav}
        </div>
        <UserBox user={user} isAdmin={isAdmin} onLogout={() => logout()} />
      </aside>

      {/* Thanh tren (man hinh nho) */}
      <header className="sticky top-0 z-30 flex items-center justify-between border-b border-slate-800 bg-slate-950/90 px-4 py-3 backdrop-blur lg:hidden">
        {brand}
        <div className="flex items-center gap-2">
          <CalibrationBadge user={user} />
          <button type="button" className="btn-secondary px-2.5" onClick={() => setOpen((v) => !v)} aria-label="Mở menu">
            {open ? <X className="h-5 w-5" /> : <Menu className="h-5 w-5" />}
          </button>
        </div>
      </header>
      {open && (
        <div className="space-y-4 border-b border-slate-800 bg-slate-900 p-4 lg:hidden">
          {nav}
          <UserBox user={user} isAdmin={isAdmin} onLogout={() => logout()} />
        </div>
      )}

      <main className="px-4 py-6 sm:px-6 lg:ml-64 lg:px-8">
        <Outlet />
      </main>
    </div>
  )
}

import { BrowserRouter, Routes, Route, NavLink, useLocation } from 'react-router-dom'
import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import { LayoutDashboard, MessageSquare, Database, Cpu, FileCode2, Box, Activity, SlidersHorizontal } from 'lucide-react'
import { lazy, Suspense, useState } from 'react'
import { getAuthToken, setAuthToken } from './lib/api'

const Dashboard = lazy(() => import('./pages/Dashboard'))
const Chat = lazy(() => import('./pages/Chat'))
const Data = lazy(() => import('./pages/Data'))
const Train = lazy(() => import('./pages/Train'))
const Configs = lazy(() => import('./pages/Configs'))
const ConfigBuilder = lazy(() => import('./pages/ConfigBuilder'))
const Models = lazy(() => import('./pages/Models'))
const System = lazy(() => import('./pages/System'))
const Operator = lazy(() => import('./pages/Operator'))
const Evaluations = lazy(() => import('./pages/Evaluations'))
const Artifacts = lazy(() => import('./pages/Artifacts'))

const qc = new QueryClient({ defaultOptions: { queries: { retry: 1, staleTime: 5000 } } })

const NAV = [
  { to: '/operator', icon: SlidersHorizontal, label: 'Agent' },
  { to: '/evaluations', icon: Activity, label: 'Evaluations' },
  { to: '/artifacts', icon: Box, label: 'Artifacts' },
  { to: '/',        icon: LayoutDashboard,   label: 'Dashboard' },
  { to: '/train',   icon: Cpu,               label: 'Train'     },
  { to: '/builder', icon: SlidersHorizontal, label: 'Builder'   },
  { to: '/chat',    icon: MessageSquare,     label: 'Chat'      },
  { to: '/data',    icon: Database,          label: 'Data'      },
  { to: '/configs', icon: FileCode2,         label: 'Configs'   },
  { to: '/models',  icon: Box,               label: 'Models'    },
  { to: '/system',  icon: Activity,          label: 'System'    },
]

function Sidebar() {
  const loc = useLocation()
  const [showAccess, setShowAccess] = useState(false)
  const [token, setToken] = useState(getAuthToken)
  return (
    <aside className="studio-sidebar" style={{
      width: 200, minHeight: '100dvh',
      background: 'var(--color-surface)',
      borderRight: '1px solid var(--color-line)',
      display: 'flex', flexDirection: 'column',
      position: 'fixed', top: 0, left: 0, zIndex: 50,
    }}>
      <div className="studio-brand">
        <img src="/favicon.svg" width="40" height="40" alt="" />
        <div><strong>DeskBison</strong><span>Studio</span></div>
      </div>

      {/* Nav */}
      <nav style={{ flex: 1, padding: '8px 6px', display: 'flex', flexDirection: 'column', gap: 1 }}>
        {NAV.map(({ to, icon: Icon, label }) => {
          const active = to === '/' ? loc.pathname === '/' : loc.pathname.startsWith(to)
          return (
            <NavLink key={to} to={to} style={{
              display: 'flex', alignItems: 'center', gap: 9,
              padding: '8px 10px', borderRadius: 8,
              textDecoration: 'none', fontSize: 13, fontWeight: active ? 500 : 400,
              color: active ? 'var(--color-ink)' : 'var(--color-ink-2)',
              background: active ? 'var(--color-surface-3)' : 'transparent',
              transition: 'background .12s, color .12s',
            }}>
              <Icon size={15} strokeWidth={active ? 2 : 1.75} />
              {label}
            </NavLink>
          )
        })}
      </nav>

      {/* Footer */}
      <div style={{
        padding: '10px 14px', borderTop: '1px solid var(--color-line)',
        fontSize: 11, color: 'var(--color-ink-3)',
        display: 'flex', alignItems: 'center', justifyContent: 'space-between',
      }}>
        <button type="button" className="btn" onClick={() => setShowAccess(value => !value)} aria-expanded={showAccess}>Server access</button>
        <span style={{ fontFamily: 'var(--font-mono)' }}>v0.1.0</span>
      </div>
      {showAccess && <form onSubmit={event => { event.preventDefault(); setAuthToken(token); qc.invalidateQueries(); setShowAccess(false) }} style={{ padding: 12 }}>
        <label style={{ fontSize: 12 }}>Server access token<input className="input" type="password" autoComplete="off" value={token} onChange={event => setToken(event.target.value)} /></label>
        <button type="submit" className="btn" style={{ marginTop: 8 }}>Apply</button><small style={{ display: 'block', marginTop: 6 }}>Stored for this browser tab.</small>
      </form>}
    </aside>
  )
}

function Layout({ children }: { children: React.ReactNode }) {
  return (
    <div className="studio-layout" style={{ display: 'flex', minHeight: '100dvh' }}>
      <Sidebar />
      <main className="studio-main" style={{ marginLeft: 200, flex: 1, minHeight: '100dvh', overflow: 'auto' }}>
        {children}
      </main>
    </div>
  )
}

export default function App() {
  return (
    <QueryClientProvider client={qc}>
      <BrowserRouter>
        <Layout>
          <Suspense fallback={<p role="status" style={{ padding: 28 }}>Loading view…</p>}>
            <Routes>
              <Route path="/operator" element={<Operator />} />
              <Route path="/evaluations" element={<Evaluations />} />
              <Route path="/artifacts" element={<Artifacts />} />
              <Route path="/"        element={<Dashboard />} />
              <Route path="/train"   element={<Train />} />
              <Route path="/builder" element={<ConfigBuilder />} />
              <Route path="/chat"    element={<Chat />} />
              <Route path="/data"    element={<Data />} />
              <Route path="/configs" element={<Configs />} />
              <Route path="/models"  element={<Models />} />
              <Route path="/system"  element={<System />} />
            </Routes>
          </Suspense>
        </Layout>
      </BrowserRouter>
    </QueryClientProvider>
  )
}

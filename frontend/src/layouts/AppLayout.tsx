import { NavLink, Outlet, useNavigate } from 'react-router-dom';
import {
  BarChart3,
  Bell,
  Car,
  ClipboardList,
  FileText,
  Gauge,
  LogOut,
  Moon,
  Route,
  Settings,
  ShieldAlert,
  Sun,
  Users,
} from 'lucide-react';
import { useEffect, useState } from 'react';

import { useAuth } from '../context/AuthContext';

const nav = [
  { to: '/', label: 'Dashboard', icon: Gauge },
  { to: '/drivers', label: 'Drivers', icon: Users },
  { to: '/vehicles', label: 'Vehicles', icon: Car },
  { to: '/trips', label: 'Trips', icon: Route },
  { to: '/incidents', label: 'Incidents', icon: ShieldAlert },
  { to: '/evaluations', label: 'Evaluations', icon: ClipboardList },
  { to: '/analytics', label: 'Analytics', icon: BarChart3 },
  { to: '/reports', label: 'Reports', icon: FileText },
  { to: '/notifications', label: 'Notifications', icon: Bell },
  { to: '/settings', label: 'Settings', icon: Settings },
];

export default function AppLayout() {
  const { user, logout } = useAuth();
  const navigate = useNavigate();
  const [dark, setDark] = useState(false);

  useEffect(() => {
    document.documentElement.classList.toggle('dark', dark);
  }, [dark]);

  return (
    <div className="min-h-screen bg-slate-50 text-slate-950 dark:bg-slate-950 dark:text-slate-100">
      <aside className="fixed inset-y-0 left-0 hidden w-64 border-r border-slate-200 bg-white px-3 py-4 dark:border-slate-800 dark:bg-slate-900 lg:block">
        <div className="mb-6 px-3">
          <p className="text-xl font-bold">FleetScore</p>
          <p className="text-xs text-slate-500 dark:text-slate-400">Driver Evaluation Platform</p>
        </div>
        <nav className="space-y-1">
          {nav.map((item) => {
            const Icon = item.icon;
            return (
              <NavLink
                key={item.to}
                to={item.to}
                className={({ isActive }) =>
                  `flex items-center gap-3 rounded-lg px-3 py-2 text-sm font-medium ${
                    isActive
                      ? 'bg-cyan-50 text-blue-700 dark:bg-slate-800 dark:text-cyan-300'
                      : 'text-slate-600 hover:bg-slate-100 dark:text-slate-300 dark:hover:bg-slate-800'
                  }`
                }
              >
                <Icon size={18} />
                {item.label}
              </NavLink>
            );
          })}
        </nav>
      </aside>
      <div className="lg:pl-64">
        <header className="sticky top-0 z-10 border-b border-slate-200 bg-white/95 px-4 py-3 backdrop-blur dark:border-slate-800 dark:bg-slate-950/95">
          <div className="flex items-center justify-between gap-3">
            <div>
              <p className="text-sm text-slate-500 dark:text-slate-400">Operations Command</p>
              <h1 className="text-lg font-semibold">Fleet Performance Management</h1>
            </div>
            <div className="flex items-center gap-2">
              <button
                aria-label="Toggle dark mode"
                className="grid h-10 w-10 place-items-center rounded-lg border border-slate-200 text-slate-600 dark:border-slate-700 dark:text-slate-200"
                onClick={() => setDark((value) => !value)}
              >
                {dark ? <Sun size={18} /> : <Moon size={18} />}
              </button>
              <div className="hidden text-right sm:block">
                <p className="text-sm font-semibold">{user?.first_name || user?.username || 'Guest'}</p>
                <p className="text-xs text-slate-500">{user?.role ?? 'ADMIN'}</p>
              </div>
              <button
                aria-label="Log out"
                className="grid h-10 w-10 place-items-center rounded-lg bg-slate-950 text-white dark:bg-cyan-500 dark:text-slate-950"
                onClick={() => {
                  logout();
                  navigate('/login');
                }}
              >
                <LogOut size={18} />
              </button>
            </div>
          </div>
        </header>
        <main className="mx-auto max-w-7xl px-4 py-5">
          <Outlet />
        </main>
      </div>
    </div>
  );
}

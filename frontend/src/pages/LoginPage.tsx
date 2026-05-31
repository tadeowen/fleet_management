import { FormEvent, useState } from 'react';
import { Navigate, useNavigate } from 'react-router-dom';
import { Lock, LogIn, UserRound } from 'lucide-react';

import { useAuth } from '../context/AuthContext';

export default function LoginPage() {
  const { login, user } = useAuth();
  const navigate = useNavigate();
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');

  if (user || localStorage.getItem('fleet_access_token')) {
    return <Navigate to="/" replace />;
  }

  async function submit(event: FormEvent) {
    event.preventDefault();
    setError('');
    try {
      await login(username, password);
      navigate('/');
    } catch {
      setError('Login failed. Check your username and password.');
    }
  }

  return (
    <main className="grid min-h-screen bg-slate-950 text-white lg:grid-cols-[1.1fr_0.9fr]">
      <section className="flex min-h-[46vh] items-end bg-[linear-gradient(rgba(15,23,42,.42),rgba(15,23,42,.82)),url('https://images.unsplash.com/photo-1519003722824-194d4455a60c?auto=format&fit=crop&w=1600&q=80')] bg-cover bg-center p-8">
        <div className="max-w-2xl pb-8">
          <p className="mb-3 text-sm font-semibold uppercase tracking-normal text-cyan-200">FleetScore</p>
          <h1 className="text-4xl font-bold sm:text-5xl">AI-Powered Driver Evaluation</h1>
          <p className="mt-4 max-w-xl text-base text-slate-200">
            Monitor trips, incidents, score trends, rankings, reports, and driver recommendations from one operations console.
          </p>
        </div>
      </section>
      <section className="flex items-center justify-center bg-slate-50 p-5 text-slate-950">
        <form onSubmit={submit} className="w-full max-w-md rounded-lg border border-slate-200 bg-white p-6 shadow-sm">
          <h2 className="text-2xl font-bold">Sign in</h2>
          <p className="mt-1 text-sm text-slate-500">Use your administrator, supervisor, or driver account.</p>
          <label className="mt-6 block text-sm font-medium">
            Username
            <span className="mt-2 flex items-center gap-2 rounded-lg border border-slate-200 px-3 py-2">
              <UserRound size={18} className="text-slate-400" />
              <input className="w-full outline-none" value={username} onChange={(event) => setUsername(event.target.value)} />
            </span>
          </label>
          <label className="mt-4 block text-sm font-medium">
            Password
            <span className="mt-2 flex items-center gap-2 rounded-lg border border-slate-200 px-3 py-2">
              <Lock size={18} className="text-slate-400" />
              <input className="w-full outline-none" type="password" value={password} onChange={(event) => setPassword(event.target.value)} />
            </span>
          </label>
          {error && <p className="mt-3 rounded-lg bg-rose-50 px-3 py-2 text-sm text-rose-700">{error}</p>}
          <button className="mt-6 flex w-full items-center justify-center gap-2 rounded-lg bg-blue-700 px-4 py-3 font-semibold text-white hover:bg-blue-800">
            <LogIn size={18} />
            Sign in
          </button>
        </form>
      </section>
    </main>
  );
}

import { useEffect, useState } from 'react';
import { AlertTriangle, Car, Gauge, Route, ShieldCheck, Users } from 'lucide-react';
import { Area, AreaChart, Bar, BarChart, CartesianGrid, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts';

import DataTable from '../components/DataTable';
import StatCard from '../components/StatCard';
import { DashboardPayload, getDashboard, runEvaluations } from '../services/api';

const fallback: DashboardPayload = {
  totals: { drivers: 0, active_drivers: 0, vehicles: 0, trips: 0, incidents: 0, average_performance_score: 0 },
  incident_trends: [],
  fuel_trends: [],
  rankings: [],
};

export default function DashboardPage() {
  const [data, setData] = useState<DashboardPayload>(fallback);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    getDashboard()
      .then(setData)
      .finally(() => setLoading(false));
  }, []);

  return (
    <div className="space-y-5">
      <div className="flex flex-col justify-between gap-3 sm:flex-row sm:items-center">
        <div>
          <h2 className="text-2xl font-bold">Dashboard</h2>
          <p className="text-sm text-slate-500 dark:text-slate-400">Live view of fleet performance, risk, fuel, and rankings.</p>
        </div>
        <button
          className="inline-flex items-center justify-center gap-2 rounded-lg bg-blue-700 px-4 py-2 text-sm font-semibold text-white"
          onClick={() => runEvaluations().then(() => getDashboard().then(setData))}
        >
          <Gauge size={18} />
          Run evaluations
        </button>
      </div>
      <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-6">
        <StatCard icon={<Users size={20} />} label="Drivers" value={data.totals.drivers} tone="bg-cyan-100 text-cyan-700" />
        <StatCard icon={<ShieldCheck size={20} />} label="Active" value={data.totals.active_drivers} tone="bg-emerald-100 text-emerald-700" />
        <StatCard icon={<Car size={20} />} label="Vehicles" value={data.totals.vehicles} tone="bg-blue-100 text-blue-700" />
        <StatCard icon={<Route size={20} />} label="Trips" value={data.totals.trips} tone="bg-amber-100 text-amber-700" />
        <StatCard icon={<AlertTriangle size={20} />} label="Incidents" value={data.totals.incidents} tone="bg-rose-100 text-rose-700" />
        <StatCard icon={<Gauge size={20} />} label="Avg score" value={Number(data.totals.average_performance_score).toFixed(1)} tone="bg-violet-100 text-violet-700" />
      </div>
      <div className="grid gap-4 lg:grid-cols-2">
        <section className="rounded-lg border border-slate-200 bg-white p-4 shadow-sm dark:border-slate-800 dark:bg-slate-900">
          <h3 className="mb-3 text-sm font-semibold">Incident Trends</h3>
          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <AreaChart data={data.incident_trends}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="month" />
                <YAxis allowDecimals={false} />
                <Tooltip />
                <Area dataKey="count" stroke="#e11d48" fill="#fecdd3" />
              </AreaChart>
            </ResponsiveContainer>
          </div>
        </section>
        <section className="rounded-lg border border-slate-200 bg-white p-4 shadow-sm dark:border-slate-800 dark:bg-slate-900">
          <h3 className="mb-3 text-sm font-semibold">Fuel Consumption</h3>
          <div className="h-72">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={data.fuel_trends}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="month" />
                <YAxis />
                <Tooltip />
                <Bar dataKey="fuel" fill="#06b6d4" />
                <Bar dataKey="distance" fill="#f59e0b" />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </section>
      </div>
      <DataTable title={loading ? 'Loading rankings' : 'Monthly Rankings'} rows={data.rankings} columns={[{ key: 'driver', header: 'Driver' }, { key: 'score', header: 'Score' }, { key: 'trend', header: 'Trend' }]} />
    </div>
  );
}

import { useEffect, useMemo, useState } from 'react';
import { Download, Plus, RefreshCcw, Search } from 'lucide-react';

import DataTable from '../components/DataTable';
import { getList } from '../services/api';

const config = {
  drivers: {
    title: 'Driver Management',
    path: '/drivers/',
    columns: [
      { key: 'driver_id', header: 'Driver ID' },
      { key: 'full_name', header: 'Name' },
      { key: 'license_number', header: 'License' },
      { key: 'status', header: 'Status' },
    ],
  },
  vehicles: {
    title: 'Vehicle Management',
    path: '/vehicles/',
    columns: [
      { key: 'registration_number', header: 'Registration' },
      { key: 'vehicle_type', header: 'Type' },
      { key: 'manufacturer', header: 'Manufacturer' },
      { key: 'status', header: 'Status' },
    ],
  },
  trips: {
    title: 'Trip Management',
    path: '/trips/',
    columns: [
      { key: 'trip_id', header: 'Trip ID' },
      { key: 'route', header: 'Route' },
      { key: 'distance_km', header: 'Distance' },
      { key: 'status', header: 'Status' },
    ],
  },
  incidents: {
    title: 'Incident Management',
    path: '/incidents/',
    columns: [
      { key: 'incident_id', header: 'Incident ID' },
      { key: 'incident_type', header: 'Type' },
      { key: 'severity', header: 'Severity' },
      { key: 'status', header: 'Status' },
    ],
  },
  evaluations: {
    title: 'Driver Evaluations',
    path: '/evaluations/',
    columns: [
      { key: 'driver_name', header: 'Driver' },
      { key: 'performance_score', header: 'Score' },
      { key: 'safety_score', header: 'Safety' },
      { key: 'trend', header: 'Trend' },
    ],
  },
  reports: {
    title: 'Reports',
    path: '/reports/',
    columns: [
      { key: 'title', header: 'Title' },
      { key: 'report_type', header: 'Type' },
      { key: 'file_format', header: 'Format' },
      { key: 'created_at', header: 'Created' },
    ],
  },
  notifications: {
    title: 'Notifications',
    path: '/notifications/',
    columns: [
      { key: 'title', header: 'Title' },
      { key: 'notification_type', header: 'Type' },
      { key: 'read', header: 'Read' },
      { key: 'created_at', header: 'Created' },
    ],
  },
} as const;

type Entity = keyof typeof config;

export default function EntityPage({ entity }: { entity: Entity }) {
  const page = config[entity];
  const [rows, setRows] = useState<Record<string, unknown>[]>([]);
  const [query, setQuery] = useState('');

  function load() {
    getList<Record<string, unknown>>(page.path).then(setRows).catch(() => setRows([]));
  }

  useEffect(() => {
    load();
  }, [entity]);

  const filtered = useMemo(() => {
    const value = query.trim().toLowerCase();
    if (!value) return rows;
    return rows.filter((row) => JSON.stringify(row).toLowerCase().includes(value));
  }, [query, rows]);

  return (
    <div className="space-y-5">
      <div className="flex flex-col gap-3 md:flex-row md:items-end md:justify-between">
        <div>
          <h2 className="text-2xl font-bold">{page.title}</h2>
          <p className="text-sm text-slate-500 dark:text-slate-400">Search, sort, filter, and manage records connected to the fleet API.</p>
        </div>
        <div className="flex flex-wrap gap-2">
          <button className="inline-flex items-center gap-2 rounded-lg border border-slate-200 px-3 py-2 text-sm font-semibold dark:border-slate-700">
            <Download size={16} />
            Export
          </button>
          <button onClick={load} className="inline-flex items-center gap-2 rounded-lg border border-slate-200 px-3 py-2 text-sm font-semibold dark:border-slate-700">
            <RefreshCcw size={16} />
            Refresh
          </button>
          <button className="inline-flex items-center gap-2 rounded-lg bg-blue-700 px-3 py-2 text-sm font-semibold text-white">
            <Plus size={16} />
            New
          </button>
        </div>
      </div>
      <div className="flex max-w-xl items-center gap-2 rounded-lg border border-slate-200 bg-white px-3 py-2 dark:border-slate-800 dark:bg-slate-900">
        <Search size={18} className="text-slate-400" />
        <input
          className="w-full bg-transparent text-sm outline-none"
          placeholder={`Search ${page.title.toLowerCase()}`}
          value={query}
          onChange={(event) => setQuery(event.target.value)}
        />
      </div>
      <DataTable title={page.title} rows={filtered} columns={page.columns} />
    </div>
  );
}

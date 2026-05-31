import axios from 'axios';

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL ?? 'http://localhost:8000/api',
});

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('fleet_access_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export type DashboardPayload = {
  totals: {
    drivers: number;
    active_drivers: number;
    vehicles: number;
    trips: number;
    incidents: number;
    average_performance_score: number;
  };
  incident_trends: Array<{ month: string; count: number }>;
  fuel_trends: Array<{ month: string; fuel: number; distance: number }>;
  rankings: Array<{ driver: string; score: number; trend: string }>;
};

export async function login(username: string, password: string) {
  const { data } = await api.post('/auth/login/', { username, password });
  localStorage.setItem('fleet_access_token', data.access);
  localStorage.setItem('fleet_refresh_token', data.refresh);
  localStorage.setItem('fleet_user', JSON.stringify(data.user));
  return data.user;
}

export async function getDashboard() {
  const { data } = await api.get<DashboardPayload>('/analytics/dashboard/');
  return data;
}

export async function getList<T>(path: string) {
  const { data } = await api.get(path);
  return (Array.isArray(data) ? data : data.results ?? []) as T[];
}

export async function createItem<T>(path: string, payload: unknown) {
  const { data } = await api.post<T>(path, payload);
  return data;
}

export async function runEvaluations(driver?: number) {
  const { data } = await api.post('/evaluations/run/', driver ? { driver } : {});
  return data;
}

export default api;

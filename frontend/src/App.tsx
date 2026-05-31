import { Navigate, Route, Routes } from 'react-router-dom';
import type { ReactElement } from 'react';

import { useAuth } from './context/AuthContext';
import AppLayout from './layouts/AppLayout';
import AnalyticsPage from './pages/AnalyticsPage';
import DashboardPage from './pages/DashboardPage';
import EntityPage from './pages/EntityPage';
import LoginPage from './pages/LoginPage';
import SettingsPage from './pages/SettingsPage';

function Protected({ children }: { children: ReactElement }) {
  const { user } = useAuth();
  return user || localStorage.getItem('fleet_access_token') ? children : <Navigate to="/login" replace />;
}

export default function App() {
  return (
    <Routes>
      <Route path="/login" element={<LoginPage />} />
      <Route
        element={
          <Protected>
            <AppLayout />
          </Protected>
        }
      >
        <Route index element={<DashboardPage />} />
        <Route path="drivers" element={<EntityPage entity="drivers" />} />
        <Route path="vehicles" element={<EntityPage entity="vehicles" />} />
        <Route path="trips" element={<EntityPage entity="trips" />} />
        <Route path="incidents" element={<EntityPage entity="incidents" />} />
        <Route path="evaluations" element={<EntityPage entity="evaluations" />} />
        <Route path="analytics" element={<AnalyticsPage />} />
        <Route path="reports" element={<EntityPage entity="reports" />} />
        <Route path="notifications" element={<EntityPage entity="notifications" />} />
        <Route path="settings" element={<SettingsPage />} />
      </Route>
    </Routes>
  );
}

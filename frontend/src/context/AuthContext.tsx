import { createContext, PropsWithChildren, useContext, useMemo, useState } from 'react';

import { login as apiLogin } from '../services/api';

export type FleetUser = {
  id: number;
  username: string;
  email: string;
  first_name: string;
  last_name: string;
  role: 'ADMIN' | 'SUPERVISOR' | 'DRIVER';
};

type AuthState = {
  user: FleetUser | null;
  login: (username: string, password: string) => Promise<void>;
  logout: () => void;
};

const AuthContext = createContext<AuthState | undefined>(undefined);

export function AuthProvider({ children }: PropsWithChildren) {
  const [user, setUser] = useState<FleetUser | null>(() => {
    const stored = localStorage.getItem('fleet_user');
    return stored ? JSON.parse(stored) : null;
  });

  const value = useMemo<AuthState>(
    () => ({
      user,
      async login(username, password) {
        const nextUser = await apiLogin(username, password);
        setUser(nextUser);
      },
      logout() {
        localStorage.removeItem('fleet_access_token');
        localStorage.removeItem('fleet_refresh_token');
        localStorage.removeItem('fleet_user');
        setUser(null);
      },
    }),
    [user],
  );

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

export function useAuth() {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used inside AuthProvider');
  }
  return context;
}

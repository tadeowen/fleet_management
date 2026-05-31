import { ReactNode } from 'react';

type Props = {
  icon: ReactNode;
  label: string;
  value: string | number;
  tone: string;
};

export default function StatCard({ icon, label, value, tone }: Props) {
  return (
    <div className="rounded-lg border border-slate-200 bg-white p-4 shadow-sm dark:border-slate-800 dark:bg-slate-900">
      <div className="flex items-center justify-between gap-3">
        <div>
          <p className="text-xs font-semibold uppercase tracking-normal text-slate-500 dark:text-slate-400">{label}</p>
          <p className="mt-2 text-2xl font-bold text-slate-950 dark:text-white">{value}</p>
        </div>
        <div className={`grid h-11 w-11 place-items-center rounded-lg ${tone}`}>{icon}</div>
      </div>
    </div>
  );
}

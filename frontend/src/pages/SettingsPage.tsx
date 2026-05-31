import { Save } from 'lucide-react';

export default function SettingsPage() {
  return (
    <div className="space-y-5">
      <div>
        <h2 className="text-2xl font-bold">Settings</h2>
        <p className="text-sm text-slate-500 dark:text-slate-400">Configure scoring weights, security, and notification preferences.</p>
      </div>
      <section className="grid gap-4 rounded-lg border border-slate-200 bg-white p-4 shadow-sm dark:border-slate-800 dark:bg-slate-900 md:grid-cols-2">
        {['Safety weight', 'Punctuality weight', 'Fuel efficiency weight', 'Attendance weight', 'Customer satisfaction weight'].map((label, index) => (
          <label key={label} className="text-sm font-medium">
            {label}
            <input
              className="mt-2 w-full rounded-lg border border-slate-200 bg-transparent px-3 py-2 outline-none dark:border-slate-700"
              defaultValue={[30, 25, 20, 15, 10][index]}
              type="number"
              min="0"
              max="100"
            />
          </label>
        ))}
        <label className="flex items-center gap-3 text-sm font-medium">
          <input type="checkbox" defaultChecked className="h-5 w-5" />
          Email license and insurance expiry alerts
        </label>
      </section>
      <button className="inline-flex items-center gap-2 rounded-lg bg-blue-700 px-4 py-2 text-sm font-semibold text-white">
        <Save size={18} />
        Save settings
      </button>
    </div>
  );
}

export default function RoutingRules({ rules }: { rules: Array<{ id: number; name: string; target_queue: string; enabled: boolean }> }) {
  return (
    <section className="rounded-md border border-line bg-white p-4">
      <h2 className="text-base font-semibold text-ink">Routing Rules</h2>
      <div className="mt-3 divide-y divide-line">
        {rules.map((rule) => (
          <div key={rule.id} className="flex items-center justify-between py-3 text-sm">
            <div>
              <div className="font-medium text-ink">{rule.name}</div>
              <div className="text-slate-500">Routes to {rule.target_queue}</div>
            </div>
            <span className={`rounded px-2 py-1 text-xs font-semibold ${rule.enabled ? 'bg-emerald-100 text-emerald-800' : 'bg-slate-200 text-slate-600'}`}>{rule.enabled ? 'Enabled' : 'Off'}</span>
          </div>
        ))}
      </div>
    </section>
  );
}

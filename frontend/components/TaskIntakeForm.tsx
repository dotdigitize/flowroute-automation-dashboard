export default function TaskIntakeForm() {
  return (
    <section className="rounded-md border border-line bg-white p-4">
      <h2 className="text-base font-semibold text-ink">Task Intake</h2>
      <div className="mt-4 grid gap-3">
        <label className="text-sm font-medium text-slate-700">Workflow</label>
        <select className="rounded-md border border-line px-3 py-2 text-sm">
          <option>IT Support Request</option>
          <option>Marketing Campaign Request</option>
          <option>Client Onboarding</option>
          <option>Purchase Approval</option>
          <option>Content Production Request</option>
        </select>
        <label className="text-sm font-medium text-slate-700">Request title</label>
        <input className="rounded-md border border-line px-3 py-2 text-sm" placeholder="Describe the work request" />
        <label className="text-sm font-medium text-slate-700">Priority</label>
        <select className="rounded-md border border-line px-3 py-2 text-sm">
          <option>normal</option>
          <option>high</option>
        </select>
        <button className="mt-2 rounded-md bg-accent px-4 py-2 text-sm font-semibold text-white">Create Local Preview</button>
      </div>
    </section>
  );
}

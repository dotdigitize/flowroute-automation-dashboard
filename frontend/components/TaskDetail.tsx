import type { Task } from '../hooks/useFlowRoute';

export default function TaskDetail({ task }: { task: Task }) {
  return (
    <section className="rounded-md border border-line bg-white p-4">
      <h2 className="text-base font-semibold text-ink">Task Detail</h2>
      <div className="mt-3">
        <div className="text-lg font-semibold">{task.title}</div>
        <div className="text-sm text-slate-500">{task.requester_name} · {task.queue} · {task.priority}</div>
      </div>
      <div className="mt-4 grid gap-4 md:grid-cols-2">
        <Panel title="Form Data" items={Object.entries(task.form_data).map(([key, value]) => `${key}: ${String(value)}`)} />
        <Panel title="Events" items={(task.events || []).map((event) => String(event.message ?? event.event_type ?? 'Event'))} />
        <Panel title="Reminders" items={(task.reminders || []).map((reminder) => String(reminder.message ?? 'Reminder'))} />
        <Panel title="Automation Logs" items={(task.automation_logs || []).map((log) => String(log.message ?? log.status ?? 'Automation event'))} />
      </div>
    </section>
  );
}

function Panel({ title, items }: { title: string; items: string[] }) {
  return (
    <div className="rounded-md border border-line bg-panel p-3">
      <h3 className="text-xs font-semibold uppercase text-slate-500">{title}</h3>
      <ul className="mt-2 space-y-1 text-sm text-slate-700">
        {(items.length ? items : ['No records yet']).map((item) => <li key={item}>{item}</li>)}
      </ul>
    </div>
  );
}

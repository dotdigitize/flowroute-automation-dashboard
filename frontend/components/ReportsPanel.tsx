import type { Task } from '../hooks/useFlowRoute';

export default function ReportsPanel({ tasks }: { tasks: Task[] }) {
  const queues = Array.from(new Set(tasks.map((task) => task.queue))).map((queue) => ({ queue, count: tasks.filter((task) => task.queue === queue).length }));
  const statuses = Array.from(new Set(tasks.map((task) => task.status))).map((status) => ({ status, count: tasks.filter((task) => task.status === status).length }));
  return (
    <section className="rounded-md border border-line bg-white p-4">
      <h2 className="text-base font-semibold text-ink">Reports</h2>
      <div className="mt-4 grid gap-4 md:grid-cols-2">
        <div>
          <h3 className="text-sm font-semibold text-slate-700">Queue Counts</h3>
          {queues.map((item) => <Bar key={item.queue} label={item.queue} value={item.count} />)}
        </div>
        <div>
          <h3 className="text-sm font-semibold text-slate-700">Status Aging</h3>
          {statuses.map((item) => <Bar key={item.status} label={item.status.replace('_', ' ')} value={item.count} />)}
        </div>
      </div>
    </section>
  );
}

function Bar({ label, value }: { label: string; value: number }) {
  return (
    <div className="mt-3">
      <div className="flex justify-between text-sm"><span>{label}</span><span>{value}</span></div>
      <div className="mt-1 h-2 rounded bg-slate-200"><div className="h-2 rounded bg-signal" style={{ width: `${Math.max(12, value * 20)}%` }} /></div>
    </div>
  );
}

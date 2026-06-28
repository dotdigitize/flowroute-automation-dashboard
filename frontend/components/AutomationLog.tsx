import type { Task } from '../hooks/useFlowRoute';

export default function AutomationLog({ tasks }: { tasks: Task[] }) {
  const logs: Array<{ task: string; status: string; message: string }> = tasks.flatMap((task) =>
    (task.automation_logs || []).map((log) => ({
      task: task.title,
      status: String(log.status ?? 'recorded'),
      message: String(log.message ?? 'Automation event recorded')
    }))
  );
  return (
    <section className="rounded-md border border-line bg-white p-4">
      <h2 className="text-base font-semibold text-ink">Automation Log</h2>
      <div className="mt-3 space-y-2">
        {(logs.length ? logs : [{ task: 'No task', status: 'idle', message: 'No automation events yet' }]).map((log, index) => (
          <div key={`${log.task}-${index}`} className="rounded-md border border-line bg-panel p-3 text-sm">
            <div className="font-medium text-ink">{String(log.status)}</div>
            <div className="text-slate-600">{String(log.message)}</div>
          </div>
        ))}
      </div>
    </section>
  );
}

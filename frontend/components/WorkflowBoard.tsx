import type { Task } from '../hooks/useFlowRoute';

const statuses = ['new', 'triaged', 'in_progress', 'blocked', 'completed'];

export default function WorkflowBoard({ tasks, onSelectTask, selectedTaskId }: { tasks: Task[]; onSelectTask: (id: number) => void; selectedTaskId?: number }) {
  return (
    <section className="rounded-md border border-line bg-white p-4">
      <div className="mb-4 flex items-center justify-between">
        <h2 className="text-base font-semibold text-ink">Workflow Board</h2>
        <span className="text-sm text-slate-500">{tasks.length} tasks</span>
      </div>
      <div className="grid gap-3 md:grid-cols-5">
        {statuses.map((status) => (
          <div key={status} className="min-h-56 rounded-md border border-line bg-panel p-3">
            <h3 className="mb-3 text-xs font-semibold uppercase text-slate-500">{status.replace('_', ' ')}</h3>
            <div className="space-y-2">
              {tasks.filter((task) => task.status === status).map((task) => (
                <button key={task.id} onClick={() => onSelectTask(task.id)} className={`w-full rounded-md border bg-white p-3 text-left text-sm shadow-sm ${selectedTaskId === task.id ? 'border-accent' : 'border-line'}`}>
                  <div className="font-medium text-ink">{task.title}</div>
                  <div className="mt-2 text-xs text-slate-500">{task.queue}</div>
                </button>
              ))}
            </div>
          </div>
        ))}
      </div>
    </section>
  );
}

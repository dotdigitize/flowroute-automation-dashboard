import { useState } from 'react';
import { useFlowRoute } from '../hooks/useFlowRoute';
import AutomationLog from './AutomationLog';
import ReportsPanel from './ReportsPanel';
import RoutingRules from './RoutingRules';
import TaskDetail from './TaskDetail';
import TaskIntakeForm from './TaskIntakeForm';
import WorkflowBoard from './WorkflowBoard';

export default function Dashboard() {
  const { tasks, rules, overview } = useFlowRoute();
  const [selectedTaskId, setSelectedTaskId] = useState(101);
  const selectedTask = tasks.find((task) => task.id === selectedTaskId) ?? tasks[0];
  const cards = [
    ['Open Tasks', overview.openTasks],
    ['Overdue Tasks', overview.overdueTasks],
    ['Completed This Week', overview.completedThisWeek],
    ['Automation Events', overview.automationEvents],
    ['Average Task Age', `${overview.averageTaskAge}d`]
  ];

  return (
    <main className="min-h-screen">
      <header className="border-b border-line bg-white">
        <div className="mx-auto max-w-7xl px-6 py-5">
          <h1 className="text-2xl font-semibold tracking-normal text-ink">FlowRoute Automation Dashboard</h1>
          <p className="mt-1 text-sm text-slate-600">Workflow intake, routing, reminders, automation logs, and operational reporting.</p>
        </div>
      </header>
      <div className="mx-auto grid max-w-7xl gap-5 px-6 py-6">
        <section className="grid gap-4 md:grid-cols-5">
          {cards.map(([label, value]) => (
            <div key={label} className="rounded-md border border-line bg-white p-4">
              <div className="text-xs font-medium uppercase text-slate-500">{label}</div>
              <div className="mt-2 text-3xl font-semibold text-ink">{value}</div>
            </div>
          ))}
        </section>
        <section className="grid gap-5 lg:grid-cols-[1.35fr_0.85fr]">
          <WorkflowBoard tasks={tasks} onSelectTask={setSelectedTaskId} selectedTaskId={selectedTask?.id} />
          <TaskIntakeForm />
        </section>
        <section className="grid gap-5 lg:grid-cols-[0.95fr_1.05fr]">
          {selectedTask && <TaskDetail task={selectedTask} />}
          <ReportsPanel tasks={tasks} />
        </section>
        <section className="grid gap-5 lg:grid-cols-2">
          <RoutingRules rules={rules} />
          <AutomationLog tasks={tasks} />
        </section>
      </div>
    </main>
  );
}

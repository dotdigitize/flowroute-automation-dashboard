import { useEffect, useMemo, useState } from 'react';

export type Task = {
  id: number;
  title: string;
  requester_name: string;
  priority: string;
  status: string;
  queue: string;
  due_at?: string;
  form_data: Record<string, unknown>;
  events: Array<Record<string, unknown>>;
  reminders: Array<Record<string, unknown>>;
  automation_logs: Array<Record<string, unknown>>;
};

const sampleTasks: Task[] = [
  { id: 101, title: 'VPN outage for sales team', requester_name: 'Ari Morgan', priority: 'high', status: 'in_progress', queue: 'IT Support', due_at: '2026-07-02', form_data: { issue_type: 'network', urgency: 'high' }, events: [{ message: 'Task created from intake form' }], reminders: [{ message: 'Confirm VPN fix' }], automation_logs: [{ status: 'simulated', message: 'Email event logged' }] },
  { id: 102, title: 'Q3 renewal email campaign', requester_name: 'Mina Patel', priority: 'normal', status: 'triaged', queue: 'Marketing Operations', due_at: '2026-07-05', form_data: { campaign_type: 'email campaign' }, events: [{ message: 'Routed to Marketing Operations' }], reminders: [], automation_logs: [{ status: 'skipped', message: 'Webhook skipped' }] },
  { id: 103, title: 'Onboard Acme Logistics', requester_name: 'Theo Reed', priority: 'high', status: 'new', queue: 'Client Success', due_at: '2026-07-09', form_data: { client_name: 'Acme Logistics' }, events: [{ message: 'Client onboarding task created' }], reminders: [], automation_logs: [] },
  { id: 104, title: 'Approve analytics platform renewal', requester_name: 'Lena Ortiz', priority: 'normal', status: 'blocked', queue: 'Management Approval', due_at: '2026-06-26', form_data: { amount: 12400, vendor: 'Northstar Analytics' }, events: [{ message: 'Waiting for management approval' }], reminders: [{ message: 'Follow up on approval' }], automation_logs: [] },
  { id: 105, title: 'Create product launch one-pager', requester_name: 'Noah Kim', priority: 'normal', status: 'completed', queue: 'Production Queue', due_at: '2026-07-01', form_data: { asset_type: 'one-pager' }, events: [{ message: 'Content request completed' }], reminders: [], automation_logs: [] }
];

const sampleRules = [
  { id: 1, name: 'High priority IT issue', target_queue: 'IT Support', enabled: true },
  { id: 2, name: 'Marketing request with email campaign', target_queue: 'Marketing Operations', enabled: true },
  { id: 3, name: 'Client onboarding route', target_queue: 'Client Success', enabled: true },
  { id: 4, name: 'Purchase request over threshold', target_queue: 'Management Approval', enabled: true },
  { id: 5, name: 'Content request route', target_queue: 'Production Queue', enabled: true }
];

export function useFlowRoute() {
  const [tasks, setTasks] = useState<Task[]>(sampleTasks);
  const [rules, setRules] = useState(sampleRules);

  useEffect(() => {
    fetch('/api/tasks').then((r) => (r.ok ? r.json() : sampleTasks)).then(setTasks).catch(() => setTasks(sampleTasks));
    fetch('/api/routing-rules').then((r) => (r.ok ? r.json() : sampleRules)).then(setRules).catch(() => setRules(sampleRules));
  }, []);

  const overview = useMemo(() => {
    const open = tasks.filter((task) => task.status !== 'completed');
    const automationEvents = tasks.reduce((sum, task) => sum + (task.automation_logs?.length ?? 0), 0);
    return {
      openTasks: open.length,
      overdueTasks: open.filter((task) => task.due_at && new Date(task.due_at) < new Date()).length,
      completedThisWeek: tasks.filter((task) => task.status === 'completed').length,
      automationEvents,
      averageTaskAge: 3.8
    };
  }, [tasks]);

  return { tasks, rules, overview };
}

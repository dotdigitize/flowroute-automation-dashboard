USE flowroute_demo;

INSERT INTO workflow_templates (id, name, description, default_queue, active) VALUES
(1, 'IT Support Request', 'Technology help desk intake for employee support needs.', 'IT Support', TRUE),
(2, 'Marketing Campaign Request', 'Campaign planning and execution intake.', 'Marketing Operations', TRUE),
(3, 'Client Onboarding', 'New client implementation and launch coordination.', 'Client Success', TRUE),
(4, 'Purchase Approval', 'Spend request review and approval workflow.', 'Finance Review', TRUE),
(5, 'Content Production Request', 'Editorial and design request production workflow.', 'Production Queue', TRUE);

INSERT INTO intake_forms (id, workflow_template_id, name, fields_json) VALUES
(1, 1, 'IT Support Intake', JSON_ARRAY(JSON_OBJECT('name','issue_type','type','select'), JSON_OBJECT('name','urgency','type','select'))),
(2, 2, 'Campaign Request', JSON_ARRAY(JSON_OBJECT('name','campaign_type','type','select'), JSON_OBJECT('name','launch_date','type','date'))),
(3, 3, 'Client Launch Intake', JSON_ARRAY(JSON_OBJECT('name','client_name','type','text'), JSON_OBJECT('name','go_live_date','type','date'))),
(4, 4, 'Purchase Request', JSON_ARRAY(JSON_OBJECT('name','amount','type','number'), JSON_OBJECT('name','vendor','type','text'))),
(5, 5, 'Content Request', JSON_ARRAY(JSON_OBJECT('name','asset_type','type','select'), JSON_OBJECT('name','channel','type','text')));

INSERT INTO form_fields (intake_form_id, field_key, label, field_type, required, options_json) VALUES
(1, 'issue_type', 'Issue type', 'select', TRUE, JSON_ARRAY('network','hardware','software','access')),
(1, 'urgency', 'Urgency', 'select', TRUE, JSON_ARRAY('normal','high')),
(2, 'campaign_type', 'Campaign type', 'select', TRUE, JSON_ARRAY('email campaign','paid media','webinar')),
(3, 'client_name', 'Client name', 'text', TRUE, NULL),
(4, 'amount', 'Purchase amount', 'number', TRUE, NULL),
(5, 'asset_type', 'Asset type', 'select', TRUE, JSON_ARRAY('one-pager','blog post','landing page'));

INSERT INTO routing_rules (name, workflow_template_id, field_name, operator, compare_value, target_queue, priority, enabled) VALUES
('High priority IT issue', 1, 'priority', 'equals', 'high', 'IT Support', 10, TRUE),
('Marketing request with email campaign', 2, 'campaign_type', 'contains', 'email', 'Marketing Operations', 20, TRUE),
('Client onboarding route', 3, 'workflow_name', 'equals', 'Client Onboarding', 'Client Success', 30, TRUE),
('Purchase request over threshold', 4, 'amount', 'greater_than', '5000', 'Management Approval', 40, TRUE),
('Content request route', 5, 'workflow_name', 'equals', 'Content Production Request', 'Production Queue', 50, TRUE);

INSERT INTO tasks (id, workflow_template_id, title, requester_name, requester_email, priority, status, queue, assignee, due_at, form_data) VALUES
(101, 1, 'VPN outage for sales team', 'Ari Morgan', 'ari@example.com', 'high', 'in_progress', 'IT Support', 'Operations Lead', DATE_ADD(NOW(), INTERVAL 2 DAY), JSON_OBJECT('issue_type','network','urgency','high')),
(102, 2, 'Q3 renewal email campaign', 'Mina Patel', 'mina@example.com', 'normal', 'triaged', 'Marketing Operations', 'Operations Lead', DATE_ADD(NOW(), INTERVAL 5 DAY), JSON_OBJECT('campaign_type','email campaign','launch_date','2026-07-12')),
(103, 3, 'Onboard Acme Logistics', 'Theo Reed', 'theo@example.com', 'high', 'new', 'Client Success', NULL, DATE_ADD(NOW(), INTERVAL 7 DAY), JSON_OBJECT('client_name','Acme Logistics','go_live_date','2026-07-20')),
(104, 4, 'Approve analytics platform renewal', 'Lena Ortiz', 'lena@example.com', 'normal', 'blocked', 'Management Approval', 'Finance Manager', DATE_SUB(NOW(), INTERVAL 1 DAY), JSON_OBJECT('amount',12400,'vendor','Northstar Analytics')),
(105, 5, 'Create product launch one-pager', 'Noah Kim', 'noah@example.com', 'normal', 'completed', 'Production Queue', 'Content Lead', DATE_ADD(NOW(), INTERVAL 1 DAY), JSON_OBJECT('asset_type','one-pager','channel','sales enablement'));

INSERT INTO task_events (task_id, event_type, message, metadata) VALUES
(101, 'created', 'Task created from intake form.', JSON_OBJECT('source','demo workflow database')),
(102, 'routed', 'Task routed to Marketing Operations.', JSON_OBJECT('rule','Marketing request with email campaign')),
(103, 'created', 'Client onboarding task created.', JSON_OBJECT()),
(104, 'blocked', 'Waiting for management approval.', JSON_OBJECT('amount',12400)),
(105, 'completed', 'Content request completed.', JSON_OBJECT());

INSERT INTO reminders (task_id, remind_at, message, sent) VALUES
(101, DATE_ADD(NOW(), INTERVAL 1 DAY), 'Confirm VPN fix with sales team.', FALSE),
(104, DATE_SUB(NOW(), INTERVAL 2 HOUR), 'Follow up on management approval.', FALSE);

INSERT INTO automation_rules (id, name, event_type, action_type, target, config, enabled) VALUES
(1, 'Intake confirmation email', 'task_created', 'email', 'requester', JSON_OBJECT('template','intake_confirmation'), TRUE),
(2, 'Operations status webhook', 'task_status_changed', 'webhook', 'https://example.invalid/flowroute', JSON_OBJECT('timeout_seconds',10), FALSE);

INSERT INTO automation_logs (automation_rule_id, task_id, action_type, status, message, payload) VALUES
(1, 101, 'email', 'simulated', 'SMTP not configured; email event logged.', JSON_OBJECT('safe_default', TRUE)),
(2, 102, 'webhook', 'skipped', 'Webhook execution disabled; webhook event logged as skipped.', JSON_OBJECT('safe_default', TRUE));

INSERT INTO email_events (automation_log_id, recipient, subject, status, body_preview) VALUES
(1, 'ari@example.com', 'FlowRoute request received', 'simulated', 'Your request has been received.');

INSERT INTO webhook_events (automation_log_id, url, method, status, request_payload) VALUES
(2, 'https://example.invalid/flowroute', 'POST', 'skipped', JSON_OBJECT('task_id',102));

INSERT INTO report_snapshots (report_name, snapshot_data) VALUES
('overview', JSON_OBJECT('open_tasks',4,'overdue_tasks',1,'completed_this_week',1,'automation_events',2));

# Splunk Detections

Splunk detection searches that implement and contextualize portfolio detection logic.

| Search | Data Source | Purpose |
| --- | --- | --- |
| [New Local User Account Created](new-local-user-created.spl) | Windows Security Event ID `4720` | Surface account creation for analyst review |

Before deployment, update the index, sourcetype, and field mappings. Tune authorized administrators, provisioning tools, deployment workflows, and domain-controller activity according to the environment.

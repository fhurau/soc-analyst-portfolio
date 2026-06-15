# Evidence Reviewed

## Evidence Inventory

| Evidence Type | Sanitized Source | Investigative Purpose | Key Observation |
| --- | --- | --- | --- |
| SIEM logs | `[REDACTED-SIEM-INDEX]` | Correlate activity across hosts, users, processes, and time | Multi-stage activity was visible across multiple event categories |
| ELK/Kibana investigation data | `[REDACTED-DATA-VIEW]` | Search, filter, and pivot across the incident | Shared entities connected the events into one attack chain |
| Sysmon process creation | `EXEC-WS-01` | Reconstruct process ancestry and command lines | Malicious document activity led to trusted-binary abuse |
| Attachment execution | `[REDACTED-BUSINESS-DOCUMENT]` | Establish initial user execution | Business-themed attachment preceded suspicious processes |
| Parent-child relationships | `[REDACTED-PROCESS-TREE]` | Identify abnormal process lineage | Document context spawned an unexpected system binary and descendants |
| Command-line activity | `[REDACTED-COMMANDS]` | Assess execution intent and follow-on behavior | Arguments were inconsistent with expected business activity |
| Credential-related events | `[REDACTED-CREDENTIAL-DATA]` | Identify possible credential access or use | Activity required validation against credential sources and baselines |
| Authentication events | `[REDACTED-AUTH-DATA]` | Determine whether access extended to other systems | New account, source, or destination combinations were investigated |
| Lateral movement indicators | `[REDACTED-REMOTE-SERVICE-DATA]` | Assess remote access or execution | Potential remote-service activity required corroboration |
| Impact indicators | `[REDACTED-FILE-ACTIVITY]` | Assess encryption or business disruption | Ransomware-like behavior was reviewed but not assumed |

## Review Method

### SIEM and Kibana Analysis

- Defined the incident window around the initial attachment execution.
- Pivoted on user, hostname, process identifier, parent identifier, image, hash, and command line.
- Normalized timestamps before correlating different event sources.
- Expanded searches from the initial endpoint to related accounts and hosts.

### Process Lineage Analysis

- Identified the process associated with opening the attachment.
- Traced child and descendant processes through Sysmon events.
- Compared trusted-binary execution with expected administrative baselines.
- Reviewed commands, file paths, hashes, integrity context, and user ownership.

### Credential Investigation

- Reviewed processes and commands for access to credential-related operating-system components or stored secrets.
- Examined authentication events following the suspicious activity.
- Distinguished attempted access from confirmed credential acquisition.
- Avoided selecting between OS Credential Dumping and Credentials from Password Stores without source-specific evidence.

### Lateral Movement Analysis

- Reviewed remote logons, destination hosts, network connections, and service-specific telemetry.
- Correlated account use with source and destination process activity.
- Looked for remote execution or service creation following authentication.
- Treated isolated network access as insufficient to confirm lateral movement.

### Impact Assessment

- Reviewed file creation, modification, rename, and deletion patterns.
- Searched for commands targeting backups, recovery settings, or security controls.
- Assessed whether activity showed encryption rather than ordinary file access.
- Kept possible ransomware behavior conditional until direct impact evidence was available.

## Correlation Findings

| Correlation | Assessment |
| --- | --- |
| Phishing delivery to attachment execution | Supports initial access and user execution |
| Attachment execution to trusted-binary child process | Supports system-binary proxy execution |
| Trusted binary to follow-on process or file | Supports multi-stage payload activity |
| Credential-related activity to authentication events | Supports investigation of credential use |
| Authentication to remote-service telemetry | Supports lateral-movement assessment |
| Process activity to high-volume file changes | Supports impact assessment |

## IOC and Behavior Categories

| Category | Public Representation |
| --- | --- |
| Email and attachment | `[REDACTED-DELIVERY-IOC]` |
| File hash or payload | `[REDACTED-FILE-IOC]` |
| Trusted system binary | `[REDACTED-LOLBIN]` |
| Command-line pattern | `[REDACTED-COMMAND-IOC]` |
| Account and authentication | `[REDACTED-IDENTITY-IOC]` |
| Remote-service behavior | `[REDACTED-LATERAL-IOC]` |
| Impact behavior | `[REDACTED-IMPACT-IOC]` |

## Evidence Limitations

- Exact SIEM queries, fields, timestamps, commands, and indicators are withheld.
- Trusted-binary execution is suspicious only when its arguments, ancestry, and context are abnormal.
- Credential-related behavior does not identify the credential source without direct evidence.
- Authentication to another host does not by itself prove lateral movement.
- High-volume file activity does not prove encryption for impact.
- Missing events may reflect telemetry or retention gaps.

## Handling Note

This evidence register is intentionally spoiler-safe. It contains no flags, exact answers, copied public write-up material, or reproducible challenge-solving sequence.

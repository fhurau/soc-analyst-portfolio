# Evidence Reviewed

## Evidence Inventory

| Evidence Type | Sanitized Source | Investigative Purpose | Key Observation |
| --- | --- | --- | --- |
| Phishing email | `[REDACTED-EMAIL]` | Assess delivery, sender, recipient, and social-engineering context | Resume-themed message targeted an HR employee |
| Malicious document | `[REDACTED-RESUME-DOCUMENT]` | Review metadata, embedded content, and execution capability | Attachment contained macro or embedded-script behavior |
| Macro or script artifact | `[REDACTED-SCRIPT]` | Determine how document interaction led to execution | Embedded logic initiated a suspicious execution chain |
| Process tree | `HR-WS-01` | Reconstruct parent-child process relationships | Document application spawned an unexpected execution path |
| File artifacts | `[REDACTED-FILE-SET]` | Identify staged, created, modified, or executed files | Follow-on artifacts aligned with the suspicious process chain |
| Memory dump | `[REDACTED-MEMORY-IMAGE]` | Recover volatile process, command, module, and connection context | Runtime indicators corroborated malicious activity |
| Network connections | `[REDACTED-NETWORK-DATA]` | Review post-execution destinations and protocols | Outbound communication followed staged activity |
| Potential C2 indicators | `[REDACTED-DOMAIN/IP/URL]` | Support scoping, blocking, and C2 assessment | External infrastructure required further validation |

## Review Method

### Email and Document Triage

- Reviewed the sender, recipient, subject, attachment, and delivery context.
- Assessed whether the resume pretext matched the recipient's business role.
- Examined document metadata and embedded macro or script behavior.
- Recorded file hashes and indicators privately, then replaced them with redacted labels.

### Process Tree Analysis

- Identified the process responsible for opening the attachment.
- Traced child and descendant processes associated with document execution.
- Reviewed command-line context and execution timing.
- Distinguished normal document-application behavior from suspicious interpreter or command activity.

### File Artifact Review

- Identified files created, modified, or accessed during the incident window.
- Correlated artifacts with process identifiers and timestamps.
- Categorized artifacts as delivery, script, staged payload, configuration, or unknown.
- Avoided assigning purpose where the evidence was inconclusive.

### Memory Forensics

- Reviewed active and recently terminated processes.
- Examined available command lines, loaded components, handles, and network state.
- Used runtime evidence to corroborate the process tree and staged execution.
- Treated isolated memory strings as leads until supported by additional context.

### Network Analysis

- Reviewed connections associated with `HR-WS-01` and suspicious processes.
- Correlated destination, protocol, timing, and process context.
- Assessed whether traffic was consistent with payload retrieval or command and control.
- Withheld exact indicators from the public report.

## Correlation Findings

| Correlation | Assessment |
| --- | --- |
| Email delivery to document opening | Supports spearphishing as initial access |
| Document opening to child-process execution | Supports malicious-file user execution |
| Child process to staged file activity | Supports follow-on payload execution |
| Process tree to memory artifacts | Corroborates runtime behavior and process lineage |
| Staged activity to outbound connection | Supports investigation of transfer or C2 behavior |
| Shared user, host, process, and time context | Supports treatment as one incident |

## IOC Categories

| Category | Public Representation |
| --- | --- |
| Sender and email metadata | `[REDACTED-EMAIL-IOC]` |
| Document filename and hash | `[REDACTED-DOCUMENT-IOC]` |
| Script or command pattern | `[REDACTED-EXECUTION-IOC]` |
| Payload filename and hash | `[REDACTED-PAYLOAD-IOC]` |
| Domain, URL, or address | `[REDACTED-NETWORK-IOC]` |
| Process relationship | Document application -> interpreter/command process -> staged activity |

## Evidence Limitations

- Exact indicators and forensic values are withheld to preserve the training exercise.
- Macro or script presence does not alone establish every action performed by the payload.
- Memory artifacts can be incomplete and require corroboration with disk and network evidence.
- An outbound connection alone does not prove command and control.
- Payload transfer, obfuscation, persistence, or data theft should be mapped only when directly supported.

## Handling Note

This evidence register contains sanitized analytical summaries only. It does not include flags, exact answers, copied public write-ups, or a reproducible walkthrough.

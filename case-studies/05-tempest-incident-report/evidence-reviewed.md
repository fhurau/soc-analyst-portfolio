# Evidence Reviewed

## Evidence Inventory

| Evidence Type | Sanitized Source | Investigative Purpose | Key Observation |
| --- | --- | --- | --- |
| Sysmon logs | `LAB-WS-01` | Reconstruct process, file, and network activity | Word initiated an abnormal execution chain |
| Windows Event Logs | `[REDACTED-EVENT-CHANNELS]` | Establish supporting host, user, and security context | Events aligned with the endpoint incident window |
| Packet capture | `[REDACTED-PCAP]` | Review DNS and network communication | Post-execution traffic was associated with the affected host |
| Browser download evidence | `[REDACTED-BROWSER-ARTIFACT]` | Identify source, time, filename, and local download path | Malicious document was retrieved through a browser |
| Process creation events | `[REDACTED-PROCESS-TREE]` | Reconstruct parent-child lineage and commands | Microsoft Word spawned an unexpected interpreter or command process |
| DNS indicators | `[REDACTED-DOMAIN]` | Assess name resolution after execution | Suspicious DNS activity occurred in the incident window |
| Document execution chain | `[REDACTED-DOCUMENT]` | Connect download, user action, and execution | Downloaded document triggered active code execution |
| File creation events | `[REDACTED-FILE-SET]` | Identify staged or supporting artifacts | New files appeared after document execution |

## Review Method

### Browser and Download Analysis

- Identified the download time, source, filename, local path, and available reputation context.
- Correlated browser activity with file creation on disk.
- Distinguished the delivery artifact from the initial-access mechanism.
- Replaced exact URL and file values with redacted labels.

### Sysmon and Process Analysis

- Reviewed process creation, parent process, user, command line, hashes, and process identifiers.
- Traced execution from Microsoft Word to child and descendant processes.
- Correlated file creation and network events with the responsible process where telemetry allowed.
- Compared the lineage with expected document-processing behavior.

### Windows Event Analysis

- Reviewed relevant host and security events within the incident window.
- Used account, logon, service, and system context to support process analysis.
- Avoided assigning causation to events that only overlapped in time.

### DNS and PCAP Analysis

- Filtered traffic associated with `LAB-WS-01`.
- Reviewed DNS queries, responses, connection timing, protocols, and destinations.
- Correlated network behavior with suspicious process and file events.
- Assessed whether traffic represented routine access, payload retrieval, or possible C2.

## Correlation Findings

| Correlation | Assessment |
| --- | --- |
| Browser download to local file creation | Establishes how the document reached the endpoint |
| File creation to Word execution | Establishes user opening of the downloaded document |
| Word to interpreter or command child process | Supports malicious document-triggered execution |
| Command activity to new file creation | Supports staged or follow-on behavior |
| Process activity to DNS and network traffic | Supports investigation of malware communication |
| Shared host and time context across endpoint and PCAP | Supports treatment as one incident |

## IOC and Behavior Categories

| Category | Public Representation |
| --- | --- |
| Download URL or source | `[REDACTED-DOWNLOAD-IOC]` |
| Document filename and hash | `[REDACTED-DOCUMENT-IOC]` |
| Process and command pattern | `[REDACTED-EXECUTION-IOC]` |
| Created file and hash | `[REDACTED-FILE-IOC]` |
| DNS name | `[REDACTED-DNS-IOC]` |
| Address or network destination | `[REDACTED-NETWORK-IOC]` |

## Evidence Limitations

- Browser history does not establish phishing without a related message or social-delivery artifact.
- A user-initiated download does not establish drive-by compromise without malicious web content or exploitation evidence.
- An outbound connection or DNS query does not alone prove command and control.
- The exact command interpreter is withheld, so ATT&CK mapping remains at the parent technique.
- Masquerading requires evidence that a file or process was deliberately made to appear legitimate.
- Missing endpoint or network events may reflect collection and retention gaps.

## Handling Note

This evidence register contains sanitized analytical summaries only. It does not include flags, exact answers, copied public write-ups, or a reproducible walkthrough.

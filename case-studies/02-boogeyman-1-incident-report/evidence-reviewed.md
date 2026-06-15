# Evidence Reviewed

## Evidence Inventory

| Evidence Type | Sanitized Source | Investigative Purpose | Key Observation |
| --- | --- | --- | --- |
| Phishing email artifact | `[REDACTED-EMAIL-FILE]` | Assess lure, sender, recipient, and attachment context | Invoice-themed message targeted a finance user |
| Email headers | Message header block | Review routing, sender identity, and authentication context | Header details required validation against trusted mail flow |
| Attachment metadata | `[REDACTED-ATTACHMENT]` | Identify file type, name, size, and relevant hashes | Attachment was associated with the initial execution chain |
| PowerShell execution logs | `FIN-WS-01` | Reconstruct command and script activity | Suspicious PowerShell execution followed attachment interaction |
| Packet capture | `[REDACTED-PCAP]` | Identify post-execution connections and protocols | Outbound communication followed endpoint execution |
| Suspicious command execution | PowerShell event records | Assess intent and possible follow-on behavior | Command behavior was inconsistent with expected user activity |
| Network indicators | `[REDACTED-DOMAIN/IP/URL]` | Support scoping, blocking, and threat hunting | External infrastructure was associated with the incident window |

## Review Method

### Email Analysis

- Reviewed sender and recipient context.
- Examined the unpaid-invoice pretext and requested user action.
- Assessed header routing and available sender-authentication results.
- Recorded attachment metadata without publishing answer-specific values.

### Endpoint Analysis

- Identified PowerShell activity on the affected workstation.
- Compared execution timing with attachment interaction.
- Reviewed command characteristics for downloading, decoding, or follow-on execution behavior.
- Distinguished directly observed command data from analyst interpretation.

### Network Analysis

- Filtered traffic associated with `FIN-WS-01`.
- Reviewed connections after the suspicious execution.
- Examined protocol, destination, timing, and request-response context.
- Extracted indicators in a private working set and replaced them with redacted labels for publication.

## Correlation Findings

| Correlation | Assessment |
| --- | --- |
| Email delivery to attachment interaction | Supports phishing as the initial-access mechanism |
| Attachment interaction to PowerShell execution | Supports user-triggered malicious execution |
| PowerShell execution to outbound traffic | Supports related post-compromise network activity |
| User, host, and time alignment | Supports treatment as one incident rather than unrelated alerts |

## Evidence Limitations

- Exact commands and indicators are withheld to keep the report spoiler-safe.
- The available high-level evidence does not independently establish persistence, lateral movement, credential theft, or exfiltration.
- PCAP visibility shows network behavior but does not by itself prove the full purpose of encrypted or application-layer traffic.
- Absence of an event in the reviewed evidence is not proof that the event did not occur.

## Handling Note

This public evidence register contains sanitized summaries only. No TryHackMe flags, exact answers, or copied write-up material are included.

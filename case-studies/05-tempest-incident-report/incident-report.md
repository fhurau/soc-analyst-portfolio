# Incident Report: Malicious Document Workstation Compromise

## Incident Details

| Field | Value |
| --- | --- |
| Case ID | `LAB-TEMP-001` |
| Severity | High |
| Classification | Malicious document-led workstation compromise |
| Status | Investigation complete |
| Environment | Defensive security training lab |
| Data sources | Sysmon, Windows events, browser artifacts, files, DNS, and PCAP |
| Analyst confidence | High |

## Executive Summary

A critical alert prompted investigation of `LAB-WS-01`. Browser evidence showed that `LAB-USER-01` downloaded a document from an untrusted source. Microsoft Word subsequently opened the file, after which Sysmon recorded suspicious child-process and command activity. File creation events and network evidence showed follow-on behavior requiring assessment for malware execution and command and control.

Endpoint and packet-capture evidence supported a consistent sequence from browser download through document execution to suspicious DNS or network communication. The incident was rated **High** because user execution resulted in confirmed endpoint compromise and external communication. The exact initial-access mechanism remains unresolved between phishing-led delivery and malicious web delivery because a browser download alone does not establish either technique.

## Affected Entities

| Entity Type | Sanitized Value | Relevance |
| --- | --- | --- |
| User | `LAB-USER-01` | User who downloaded and opened the document |
| Endpoint | `LAB-WS-01` | Workstation on which the attack chain executed |
| Browser | `[REDACTED-BROWSER]` | Application used to retrieve the document |
| Document | `[REDACTED-DOCUMENT]` | Malicious file opened in Microsoft Word |
| Command process | `[REDACTED-INTERPRETER]` | Process used for suspicious command execution |
| Network destination | `[REDACTED-DESTINATION]` | External infrastructure observed after execution |

## Detection and Triage

The investigation began with a critical endpoint alert. Triage focused on:

- The origin and time of the browser download
- The file written to disk and its metadata
- The process that opened the document
- Child processes launched by Microsoft Word
- Command-line arguments and execution context
- Files created during the incident window
- DNS queries and outbound connections after execution
- Whether network behavior was consistent with payload retrieval or command and control

The alert was escalated after Word spawned an unexpected execution path and related network activity was identified.

## Evidence Summary

### Browser and File Evidence

Browser artifacts showed retrieval of `[REDACTED-DOCUMENT]` from an untrusted location. File creation telemetry linked the download to a local path on `LAB-WS-01`. Exact URL, filename, hash, and path values are withheld.

### Process Evidence

Sysmon process creation events established that Microsoft Word opened the document and was followed by suspicious command or script execution. Parent image, child image, command line, process identifiers, user, hashes, and timestamps were used to reconstruct the lineage.

### Windows Event Evidence

Windows logs provided supporting host and user context during the incident window. Relevant event categories were correlated with Sysmon rather than interpreted in isolation.

### DNS and Network Evidence

DNS and packet-capture records showed post-execution communication involving `[REDACTED-DESTINATION]`. Query timing, protocol, destination, and request-response behavior were reviewed to determine whether the traffic was routine, payload-related, or consistent with command and control.

## Analysis

The downloaded document was opened by the user in Microsoft Word, satisfying the user-execution stage of the attack. The strongest endpoint signal was the abnormal process relationship from Word to a command or scripting interpreter. This behavior was inconsistent with ordinary document viewing and established that the file triggered active code execution.

Subsequent file creation events indicated follow-on activity beyond the original download. DNS and network telemetry occurred in the same host and time context as the suspicious process chain, allowing endpoint and PCAP evidence to be treated as parts of one incident.

The reconstructed sequence was:

1. Browser downloaded a malicious document.
2. The user opened the document in Microsoft Word.
3. The document triggered command or script execution.
4. Suspicious processes and file creation followed.
5. DNS and network communication occurred after execution.
6. Endpoint and PCAP evidence confirmed workstation compromise.

The delivery source does not by itself establish phishing or drive-by compromise. Phishing requires evidence of social delivery such as an email or message, while drive-by compromise requires malicious web content or browser exploitation context. Neither should be asserted from download history alone.

The public evidence does not independently establish persistence, privilege escalation, credential access, lateral movement, collection, exfiltration, or destructive impact.

## Timeline Reconstruction

The reconstructed sequence begins with browser delivery, continues through Microsoft Word and command execution, and ends with correlated file, DNS, and network activity. See [Incident Timeline](timeline.md).

## Evidence Reviewed

The investigation reviewed browser download artifacts, Sysmon and Windows events, process lineage, file creation, DNS indicators, and packet-capture data. See [Evidence Reviewed](evidence-reviewed.md) for the correlation method and evidence limitations.

## MITRE ATT&CK Mapping

Confirmed behavior maps to malicious-file user execution and command or scripting activity. Initial access, masquerading, application-layer C2, and DNS C2 remain unresolved or conditional. See [MITRE ATT&CK Mapping](mitre-mapping.md).

## Impact Assessment

| Impact Area | Assessment |
| --- | --- |
| Endpoint integrity | Compromised |
| User exposure | Confirmed execution in the user's session |
| External communication | Confirmed; purpose requires protocol-level validation |
| Additional hosts | Not established |
| Data loss | Not established |
| Business risk | High due to successful code execution and external communication |

## Analyst Verdict

**True positive: malicious document-led workstation compromise.**

Confidence is **High** because browser, file, process, Windows event, DNS, and packet-capture evidence support a consistent attack chain. Initial-access classification and specific C2 behavior remain dependent on additional evidence. No threat-actor attribution is made.

## Containment Recommendations

- Isolate `LAB-WS-01` while preserving forensic evidence.
- Quarantine the document and block validated download and network indicators.
- Preserve browser history, downloaded files, Sysmon events, Windows logs, DNS data, and PCAP.
- Search for matching files, hashes, process lineage, commands, domains, and destinations across the environment.
- Secure `LAB-USER-01` and revoke active sessions if credential exposure cannot be excluded.

## Remediation Recommendations

- Rebuild or restore the endpoint if system integrity cannot be demonstrated.
- Restrict active content in internet-originated documents.
- Apply endpoint controls to risky Office child processes and script interpreters.
- Rotate credentials and secrets accessible from the affected system.
- Monitor the restored host and user for recurrence.

## Detection Improvements

- Alert when Microsoft Word spawns command shells, script interpreters, or unusual binaries.
- Correlate browser downloads with document execution and child-process activity.
- Detect files created by suspicious descendants of Office applications.
- Correlate endpoint execution with DNS and outbound network activity.

See [Recommendations](recommendations.md) for prioritized controls and validation actions.

## Scope and Publication Limitations

This document is a spoiler-safe portfolio report, not a solution guide. Exact commands, filenames, hashes, URLs, domains, addresses, timestamps, flags, and challenge answers are intentionally excluded.

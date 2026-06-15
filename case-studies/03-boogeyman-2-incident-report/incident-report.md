# Incident Report: Malicious Resume Document

## Incident Details

| Field | Value |
| --- | --- |
| Case ID | `LAB-BM2-001` |
| Severity | High |
| Classification | Malicious document with staged payload execution |
| Status | Investigation complete |
| Environment | Defensive security training lab |
| Data sources | Email, document, file, process, memory, and network artifacts |
| Analyst confidence | High |

## Executive Summary

A Human Resources employee received a spearphishing email containing a resume-themed document. After the user opened the attachment, embedded macro or script behavior initiated execution on `HR-WS-01`. Subsequent evidence showed a suspicious process chain, staged file or payload activity, runtime artifacts in memory, and outbound network communication requiring investigation for command-and-control behavior.

Correlation across the email, document, process tree, memory image, file artifacts, and network records supports a **High-severity endpoint compromise**. The report confirms malicious execution and staged follow-on activity without publishing exact challenge indicators or claiming behaviors not established by the reviewed evidence.

## Affected Entities

| Entity Type | Sanitized Value | Relevance |
| --- | --- | --- |
| User | `HR-USER-01` | Recipient who opened the resume attachment |
| Endpoint | `HR-WS-01` | System on which execution and follow-on activity occurred |
| Sender | `[REDACTED-SENDER]` | Source identity associated with the phishing message |
| Document | `[REDACTED-RESUME-DOCUMENT]` | Initial malicious attachment |
| Payload artifact | `[REDACTED-PAYLOAD]` | File or runtime component associated with staged execution |
| Network destination | `[REDACTED-DESTINATION]` | External infrastructure reviewed for possible C2 |

## Detection and Triage

The investigation began with a suspicious resume submitted to an HR employee. Because receiving candidate documents is normal for the user's role, the lure had credible business context. Triage therefore focused on behavior rather than filename alone:

- Sender and email-delivery legitimacy
- Document type, metadata, and embedded content
- User interaction with the attachment
- Child processes created by the document application
- Files written or executed after the document opened
- Runtime artifacts visible in memory
- Outbound connections associated with suspicious processes

The event was escalated when document-triggered execution and follow-on process activity were identified.

## Evidence Summary

### Email and Document Evidence

The email delivered a resume-themed attachment to `HR-USER-01`. Document review identified macro or embedded-script behavior capable of initiating execution. Exact filenames, hashes, sender values, and script content are redacted.

### Process and File Evidence

The process tree showed an unusual parent-child relationship beginning with the document application and continuing into script or command execution. Follow-on activity created or accessed staged artifacts inconsistent with normal document viewing.

### Memory Evidence

Memory analysis provided runtime context that was not fully available from static files alone. It supported review of active or recently executed processes, command-line data, loaded components, network state, and other volatile indicators associated with the suspicious chain.

### Network Evidence

Network records showed communication from `HR-WS-01` after the staged activity. The destination and protocol context were reviewed for possible command and control. Exact indicators are withheld from the public report.

## Analysis

The resume theme was tailored to a business process routinely handled by Human Resources, making the attachment a plausible spearphishing lure. Opening the document provided the required user action for its embedded content to execute.

The process tree connected the document application to an unexpected interpreter or command-execution path. This relationship was more significant than the presence of either process in isolation. Staged file activity and runtime findings then demonstrated that execution continued beyond ordinary document rendering.

Memory evidence helped validate active process relationships and recover volatile context. Network activity occurring after the suspicious execution extended the investigation to possible external control or payload transfer. The combined sequence was assessed as one incident because the artifacts shared user, host, process, and time context.

The supplied evidence supports:

1. Delivery of a malicious resume attachment.
2. User execution of the document.
3. Macro or embedded-script initiated execution.
4. Staged payload or file activity.
5. Suspicious process lineage and runtime indicators.
6. Outbound communication requiring C2 assessment.

The public evidence does not independently establish persistence, privilege escalation, credential theft, lateral movement, collection, or exfiltration.

## Timeline Reconstruction

The reconstructed sequence covers phishing delivery, document execution, macro or script activity, suspicious process lineage, staged artifacts, memory findings, and outbound communication. See [Incident Timeline](timeline.md).

## Evidence Reviewed

The investigation reviewed the phishing email, malicious document, embedded logic, process tree, file artifacts, memory image, network connections, and potential C2 indicators. See [Evidence Reviewed](evidence-reviewed.md) for methods and limitations.

## MITRE ATT&CK Mapping

Confirmed behavior maps to spearphishing attachment, malicious-file user execution, and command or scripting activity. Obfuscation, ingress transfer, and application-layer C2 remain conditional. See [MITRE ATT&CK Mapping](mitre-mapping.md).

## Impact Assessment

| Impact Area | Assessment |
| --- | --- |
| Endpoint integrity | Compromised |
| User account exposure | Possible; requires credential and session review |
| Additional affected hosts | Not established from the public evidence |
| Command and control | Suspected; dependent on protocol and traffic validation |
| Data loss | Not established |
| Business risk | High due to successful code execution and staged follow-on activity |

## Analyst Verdict

**True positive: malicious document-led endpoint compromise.**

Confidence is **High** because independent email, document, process, memory, file, and network artifacts support a consistent attack chain. No threat-actor attribution is made.

## Containment Recommendations

- Isolate `HR-WS-01` while preserving volatile evidence.
- Quarantine the phishing message and attachment across the mail environment.
- Preserve the document, memory image, process data, file artifacts, and network records.
- Block validated sender, file, domain, URL, and address indicators.
- Secure `HR-USER-01` and invalidate sessions if credential exposure cannot be excluded.
- Hunt for matching document, process, file, memory, and network indicators on other systems.

## Remediation Recommendations

- Rebuild or restore the endpoint if integrity cannot be demonstrated.
- Restrict active content in untrusted documents.
- Apply endpoint controls to high-risk document child processes and script interpreters.
- Rotate credentials and secrets accessible from the affected endpoint.
- Validate system integrity before returning the endpoint to service.

## Detection Improvements

- Alert when document applications spawn script interpreters, command shells, or unusual binaries.
- Correlate inbound attachments with child-process creation, new files, and outbound communication.
- Detect staged files launched shortly after document execution.
- Retain process ancestry and memory-relevant telemetry for investigation.

See [Recommendations](recommendations.md) for prioritized actions and validation guidance.

## Scope and Publication Limitations

This report is designed for a public portfolio, not as a challenge solution. Exact indicators, commands, offsets, answer strings, flags, and procedural analysis steps are intentionally omitted.

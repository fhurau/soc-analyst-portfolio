# Incident Report: Phishing-Led Endpoint Compromise

## Incident Details

| Field | Value |
| --- | --- |
| Case ID | `LAB-BM1-001` |
| Severity | High |
| Classification | Phishing with endpoint compromise |
| Status | Investigation complete |
| Environment | Defensive security training lab |
| Data sources | Email artifact, PowerShell logs, packet capture |
| Analyst confidence | High |

## Executive Summary

A finance employee received an email impersonating a routine unpaid-invoice notification. The message contained an attachment that was opened on `FIN-WS-01`. Endpoint telemetry subsequently recorded suspicious PowerShell execution, and packet-capture analysis identified outbound communication requiring incident response.

Correlation of the email, attachment, PowerShell, and network evidence supports the conclusion that the attachment initiated malicious activity on the endpoint. The case was rated **High** because user execution resulted in confirmed endpoint compromise and external network communication. The public report uses sanitized identifiers and does not disclose challenge answers.

## Affected Entities

| Entity Type | Sanitized Value | Relevance |
| --- | --- | --- |
| User | `FIN-USER-01` | Finance employee targeted by the phishing message |
| Endpoint | `FIN-WS-01` | Workstation on which the attachment was opened |
| Email sender | `[REDACTED-SENDER]` | Untrusted sender associated with the lure |
| Attachment | `[REDACTED-ATTACHMENT]` | File linked to the initial execution chain |
| Network destination | `[REDACTED-DESTINATION]` | External destination observed after execution |

## Detection and Triage

The investigation began with review of a suspicious invoice-themed email delivered to a finance user. Initial triage focused on:

- Whether the sender and message path were legitimate
- Whether the attachment type and metadata were expected
- Whether the attachment was opened
- Whether endpoint activity followed user interaction
- Whether the endpoint communicated with unusual external infrastructure

The attachment, subsequent PowerShell execution, and related network traffic elevated the event from a suspicious email to a confirmed endpoint incident.

## Evidence Summary

### Email Evidence

Header and message review identified characteristics inconsistent with trusted business correspondence. The lure used invoice urgency to encourage attachment execution. Exact sender, routing, and attachment values are withheld in this public version.

### Endpoint Evidence

PowerShell logs recorded execution temporally associated with the attachment being opened. The command behavior was not consistent with expected finance-user activity and warranted review for payload retrieval, decoding, or follow-on execution.

### Network Evidence

Packet-capture analysis showed outbound communication from the affected endpoint after the suspicious execution. Protocol, timing, and destination context were used to correlate the traffic with endpoint activity. Exact network indicators are redacted.

## Analysis

The email established a credible initial-access path: a finance-themed lure delivered an attachment to a user whose role would make invoice communication plausible. The attachment was then opened, satisfying the required user interaction for the observed execution chain.

PowerShell activity followed the user action and provided the strongest endpoint evidence of malicious execution. Its timing and command context linked the email-delivery stage to later host behavior. Packet-capture evidence then showed suspicious outbound communication from the same endpoint, extending the sequence into network activity.

The conclusion is based on cross-source correlation rather than any single artifact:

1. Email evidence established delivery and social-engineering context.
2. Attachment metadata identified the likely execution vehicle.
3. PowerShell logs established suspicious endpoint execution.
4. PCAP evidence identified related outbound communication.
5. Shared user, host, and time context connected the evidence into one incident.

The available evidence supports compromise of `FIN-WS-01`. This public report does not claim persistence, credential theft, lateral movement, or data exfiltration because those outcomes are not established by the supplied high-level evidence.

## Timeline Reconstruction

The reconstructed sequence begins with phishing delivery, continues through attachment execution and PowerShell activity, and ends with suspicious outbound communication. See [Incident Timeline](timeline.md) for the relative event sequence and analytical notes.

## Evidence Reviewed

The investigation correlated email headers, attachment metadata, PowerShell execution logs, suspicious commands, packet-capture data, and network indicators. See [Evidence Reviewed](evidence-reviewed.md) for the evidence inventory, review method, and limitations.

## MITRE ATT&CK Mapping

Confirmed behavior maps to spearphishing attachment and PowerShell execution. Obfuscation and application-layer command and control remain conditional on artifact-level evidence. See [MITRE ATT&CK Mapping](mitre-mapping.md).

## Analyst Verdict

**True positive: phishing-led endpoint compromise.**

Confidence is **High** because independent email, endpoint, and network artifacts support a consistent attack chain. Attribution to a named threat actor is not made.

## Containment Recommendations

- Isolate `FIN-WS-01` from the network.
- Preserve the email, attachment, PowerShell logs, and packet capture.
- Block validated sender, file, domain, URL, and address indicators.
- Reset the affected user's credentials and invalidate active sessions if credential exposure cannot be excluded.
- Search for the same message, attachment, execution pattern, and destinations across the environment.

## Remediation Recommendations

- Reimage or restore the endpoint if system integrity cannot be confirmed.
- Strengthen email attachment controls and external-sender protections.
- Restrict risky Office child-process and script behavior.
- Confirm that malicious artifacts and unauthorized persistence are absent.
- Increase monitoring after recovery.

## Detection Improvements

- Correlate inbound attachments with subsequent PowerShell execution.
- Alert when Office or archive-handling processes spawn PowerShell unexpectedly.
- Correlate suspicious PowerShell activity with new outbound network communication.
- Tune detections against approved administrative and automation activity.

See [Recommendations](recommendations.md) for prioritized containment, hardening, recovery, and validation actions.

## Scope and Publication Limitations

This document is a spoiler-safe portfolio report. It excludes flags, exact room answers, public write-up content, and procedural challenge-solving steps. Redacted values should be replaced only with authorized, sanitized evidence.

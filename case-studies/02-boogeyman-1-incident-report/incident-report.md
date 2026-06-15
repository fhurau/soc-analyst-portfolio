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

## Verdict

**True positive: phishing-led endpoint compromise.**

Confidence is **High** because independent email, endpoint, and network artifacts support a consistent attack chain. Attribution to a named threat actor is not made.

## Response Actions

- Isolate `FIN-WS-01` from the network.
- Preserve the email, attachment, PowerShell logs, and packet capture.
- Block validated sender, file, domain, URL, and address indicators.
- Reset the affected user's credentials and invalidate active sessions if credential exposure cannot be excluded.
- Search for the same message, attachment, execution pattern, and destinations across the environment.
- Reimage or restore the endpoint if system integrity cannot be confirmed.
- Increase monitoring after recovery.

## Scope and Publication Limitations

This document is a spoiler-safe portfolio report. It excludes flags, exact room answers, public write-up content, and procedural challenge-solving steps. Redacted values should be replaced only with authorized, sanitized evidence.

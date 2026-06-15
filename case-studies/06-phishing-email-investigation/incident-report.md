# Incident Report: Suspicious Account-Verification Email

## Incident Details

| Field | Value |
| --- | --- |
| Case ID | `LAB-PHISH-001` |
| Severity | Medium |
| Classification | Credential-phishing attempt |
| Status | Investigation complete |
| Environment | Isolated email-analysis lab |
| Detection source | User-reported suspicious email |
| Analyst confidence | High |

## Executive Summary

A user reported an unsolicited email claiming that an unpaid invoice had placed the recipient's account at risk of suspension. The message used urgent language and included a button linking to `hxxps://secure-review.example/account/verify`.

Analysis identified a suspicious sender domain, failed sender-authentication checks in the lab header, a mismatch between the displayed organization and the link destination, and language intended to pressure the recipient into immediate action. No attachment was present. The available evidence did not show a URL click, credential submission, download, or endpoint execution.

The incident was classified as a **true-positive phishing attempt** and rated **Medium** severity because malicious intent was supported, but no compromise was confirmed.

## Affected Entities

| Entity Type | Lab Value | Relevance |
| --- | --- | --- |
| Recipient | `finance.user@corp.example` | User targeted by the phishing message |
| Sender | `billing@billing-alert.example` | Untrusted sender used to deliver the message |
| Sender domain | `billing-alert.example` | Domain inconsistent with the impersonated organization |
| URL domain | `secure-review.example` | External destination embedded in the message |
| Mailbox | `finance.user@corp.example` | Mailbox from which the artifact was reported |

## Initial Alert Context

The recipient reported the message through the organization's phishing-reporting process before interacting with the embedded link. The alert was prioritized because the email:

- Used financial and account-suspension language
- Requested immediate action
- Originated from an unfamiliar domain
- Directed the user to a different external domain
- Attempted to create urgency and discourage normal verification

## Timeline Reconstruction

All timestamps are synthetic and shown in UTC.

| Timestamp | Source | Activity | Analyst Assessment |
| --- | --- | --- | --- |
| 2026-06-10 02:14:08 | Mail gateway | Message delivered to `finance.user@corp.example` | Suspicious inbound email |
| 2026-06-10 02:18:31 | User report | Recipient reported the message | No interaction reported |
| 2026-06-10 02:24:10 | SOC triage | Header, sender, body, and URL review began | Phishing indicators identified |
| 2026-06-10 02:37:45 | SOC response | Message and indicators contained in the lab | Incident contained |

## Evidence Reviewed

- Original email artifact
- Message headers and routing data
- Envelope sender and visible `From` address
- Recipient and mailbox context
- Subject and body content
- Displayed link text and actual URL
- Available sender-authentication results
- Mailbox search for related messages

See [Email Analysis](email-analysis.md) for detailed observations and [Indicators of Compromise](iocs.md) for the sanitized indicator register.

## Evidence Summary

| Evidence Area | Observation |
| --- | --- |
| Sender identity | Unfamiliar domain did not match the organization referenced in the message |
| Authentication | Lab header recorded failed SPF and DMARC evaluation; no valid DKIM signature was present |
| Subject | Used urgency and financial consequences to encourage immediate action |
| Body | Requested account verification through an embedded link |
| URL | Displayed as a billing portal but resolved to `secure-review.example` |
| Attachment | None present |
| User interaction | No click or credential submission observed |
| Related messages | No additional recipients identified in the available lab mailbox search |

## Analysis

The message combined several common phishing characteristics: impersonation of a billing function, an urgent consequence, an unfamiliar sender domain, and a call to action hosted on a separate external domain. The sender and URL domains were unrelated to the organization described in the message.

The lab authentication results reduced confidence in the sender's legitimacy. The URL path also used account-verification terminology consistent with credential-harvesting pretexts. These observations support malicious intent even though no endpoint or network execution evidence was available.

The absence of a confirmed click materially limited the incident scope. No claim is made regarding credential theft, malware execution, command and control, or account compromise.

## MITRE ATT&CK Mapping

The confirmed behavior maps to spearphishing with a link. User execution and web-protocol command and control remain conditional because no click or post-click traffic was observed. See [MITRE ATT&CK Mapping](mitre-mapping.md).

## Analyst Verdict

**True positive: credential-phishing attempt, contained before confirmed user interaction.**

Confidence is **High** based on the sender-domain mismatch, social-engineering language, suspicious destination, and failed lab sender-authentication checks.

## Containment Recommendations

- Quarantine the reported message.
- Block the sender address and validated malicious domains at appropriate email and web controls.
- Search other mailboxes for matching sender, subject, URL, and message characteristics.
- Preserve the original email and headers for investigation.
- Confirm with the recipient that the URL was not opened and credentials were not submitted.

## Remediation Recommendations

- Remove related messages from other mailboxes if discovered.
- Reset the user's credentials and revoke sessions only if interaction or credential submission is later confirmed.
- Review email authentication and anti-impersonation controls.
- Validate URL rewriting, time-of-click analysis, and web filtering coverage.
- Document the incident outcome and close after confirming containment.

## Detection Improvements

- Alert on external messages using urgent account-verification language and embedded links.
- Detect mismatches between display names, sender domains, reply-to domains, and URL domains.
- Increase priority when SPF, DKIM, or DMARC failures coincide with suspicious URLs.
- Maintain detections for newly observed sender and destination domains.
- Correlate user-reported messages with mail-gateway and web-proxy telemetry.

See [Recommendations](recommendations.md) for prioritized actions.

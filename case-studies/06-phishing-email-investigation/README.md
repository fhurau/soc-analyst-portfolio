# Phishing Email Investigation

## Scenario Overview

A user reported an unexpected email that used urgent account-verification language and directed the recipient to a suspicious external URL. The investigation reviewed the message headers, sender identity, recipient context, subject, body, and embedded link.

The email was assessed as a phishing attempt. No attachment was present, and the available lab evidence did not show that the recipient clicked the URL, submitted credentials, or triggered endpoint activity.

## Case Summary

| Field | Value |
| --- | --- |
| Case ID | `LAB-PHISH-001` |
| Environment | Isolated email-analysis lab |
| Severity | Medium |
| Classification | Credential-phishing attempt |
| Status | Closed - contained before confirmed user interaction |
| Recipient | `finance.user@corp.example` |
| Sender | `billing@billing-alert.example` |
| Confidence | High |

## Objective

Demonstrate a structured SOC phishing-triage workflow that:

- Validates the reported message
- Examines sender and recipient context
- Reviews the subject and social-engineering language
- Extracts URL and domain indicators
- Separates confirmed evidence from unobserved activity
- Produces a defensible verdict and response recommendation

## Skills Demonstrated

- Phishing triage
- Sender and recipient analysis
- Subject and body analysis
- Email-header review
- URL and domain IOC extraction
- Evidence-based verdict writing
- MITRE ATT&CK mapping
- Containment, remediation, and detection recommendations

## Files Included

- [Incident Report](incident-report.md)
- [Email Analysis](email-analysis.md)
- [Indicators of Compromise](iocs.md)
- [MITRE ATT&CK Mapping](mitre-mapping.md)
- [Recommendations](recommendations.md)

## Data Note

All users, domains, addresses, timestamps, and message details are synthetic lab values. Domains use the reserved `.example` namespace. No production or personal data is included.

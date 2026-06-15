# Boogeyman 1: SOC Incident Report

## Overview

This case study documents a spoiler-safe investigation of a phishing-led endpoint compromise in a training lab. A finance employee received an unpaid-invoice email containing a malicious attachment. After the attachment was opened, PowerShell activity and suspicious network communication were identified and correlated across email, endpoint, and packet-capture evidence.

The report is written as a SOC incident record rather than a challenge walkthrough. Exact indicators, answer strings, and training-platform flags are omitted or replaced with public-safe placeholders.

## Case Summary

| Field | Value |
| --- | --- |
| Case ID | `LAB-BM1-001` |
| Environment | Defensive security training lab |
| Severity | High |
| Classification | Phishing with endpoint compromise |
| Status | Investigation complete |
| Primary user | `FIN-USER-01` |
| Primary endpoint | `FIN-WS-01` |
| Confidence | High |

## Investigation Scope

- Phishing email and header analysis
- Attachment metadata review
- PowerShell execution-log analysis
- Suspicious command review
- Packet-capture analysis
- Network indicator extraction
- Cross-source timeline reconstruction
- MITRE ATT&CK mapping

## Documents

- [Incident Report](incident-report.md)
- [Incident Timeline](timeline.md)
- [Evidence Reviewed](evidence-reviewed.md)
- [MITRE ATT&CK Mapping](mitre-mapping.md)
- [Recommendations](recommendations.md)

## Skills Demonstrated

- Phishing analysis
- PowerShell log analysis
- PCAP analysis
- Timeline reconstruction
- IOC extraction and sanitization
- Evidence-based ATT&CK mapping
- Professional incident reporting

## Publication Note

This public version contains no TryHackMe flags, exact room answers, or step-by-step solution instructions. Indicators that could reveal challenge answers are represented as `[REDACTED-*]`.

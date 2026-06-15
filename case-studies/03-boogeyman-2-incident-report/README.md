# Boogeyman 2: SOC Incident Report

## Overview

This case study documents a spoiler-safe investigation of a malicious resume delivered to a Human Resources employee in a defensive security lab. The investigation correlated phishing evidence, document behavior, process relationships, memory artifacts, file activity, and network communication to reconstruct a staged endpoint compromise.

The content is presented as a professional SOC incident report. Exact indicators, challenge answers, flags, and procedural walkthrough steps are excluded.

## Case Summary

| Field | Value |
| --- | --- |
| Case ID | `LAB-BM2-001` |
| Environment | Defensive security training lab |
| Severity | High |
| Classification | Malicious document with staged payload execution |
| Status | Investigation complete |
| Primary user | `HR-USER-01` |
| Primary endpoint | `HR-WS-01` |
| Confidence | High |

## Investigation Scope

- Phishing email and attachment triage
- Malicious document and macro/script analysis
- Process tree reconstruction
- Staged payload and file-artifact review
- Memory forensics
- Network and potential C2 investigation
- IOC categorization
- Incident impact assessment

## Documents

- [Incident Report](incident-report.md)
- [Incident Timeline](timeline.md)
- [Evidence Reviewed](evidence-reviewed.md)
- [MITRE ATT&CK Mapping](mitre-mapping.md)
- [Recommendations](recommendations.md)

## Skills Demonstrated

- Malicious document triage
- Macro and embedded-script analysis
- Memory forensics
- Process tree analysis
- Command-and-control investigation
- IOC categorization
- Incident impact assessment
- Professional incident reporting

## Publication Note

This public report contains no TryHackMe flags, exact room answers, copied write-up content, or step-by-step solution instructions. Challenge-sensitive values are represented as `[REDACTED-*]`.

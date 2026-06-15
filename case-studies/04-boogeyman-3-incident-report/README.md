# Boogeyman 3: SOC Incident Report

## Overview

This case study documents a spoiler-safe SIEM investigation of a follow-up phishing attack against a high-value employee in a defensive security lab. The investigation used ELK/Kibana-style telemetry and Sysmon events to reconstruct malicious attachment execution, system-binary abuse, multi-stage payload activity, credential-related behavior, lateral movement indicators, and possible impact.

The content is written as a professional SOC incident report rather than a challenge walkthrough. Exact indicators, commands, flags, and answer strings are omitted or sanitized.

## Case Summary

| Field | Value |
| --- | --- |
| Case ID | `LAB-BM3-001` |
| Environment | Defensive security training lab |
| Severity | Critical |
| Classification | Multi-stage intrusion with potential enterprise impact |
| Status | Investigation complete |
| Primary user | `EXEC-USER-01` |
| Initial endpoint | `EXEC-WS-01` |
| Confidence | High |

## Investigation Scope

- SIEM and ELK/Kibana-style log analysis
- Sysmon process creation review
- Malicious attachment execution
- Parent-child process reconstruction
- LOLBIN-style execution analysis
- Command-line and staged payload review
- Credential-access investigation
- Lateral movement analysis
- Potential ransomware or impact assessment

## Documents

- [Incident Report](incident-report.md)
- [Incident Timeline](timeline.md)
- [Evidence Reviewed](evidence-reviewed.md)
- [MITRE ATT&CK Mapping](mitre-mapping.md)
- [Recommendations](recommendations.md)

## Skills Demonstrated

- SIEM investigation
- ELK/Kibana-style log analysis
- Process lineage investigation
- LOLBIN abuse detection
- Credential-access investigation
- Lateral movement analysis
- Full attack-chain reconstruction
- Incident impact assessment

## Publication Note

This public report contains no TryHackMe flags, exact room answers, copied write-up content, or procedural solution steps. Challenge-sensitive values are represented as `[REDACTED-*]`.

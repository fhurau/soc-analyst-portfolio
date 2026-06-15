# Tempest: SOC Incident Report

## Overview

This case study documents a spoiler-safe investigation of a compromised Windows workstation following a critical security alert. A malicious document was downloaded through a browser and opened in Microsoft Word. Sysmon, Windows Event Log, file, DNS, network, and packet-capture evidence were correlated to reconstruct document execution, command activity, and suspicious outbound communication.

The case is presented as a professional SOC incident report rather than a challenge walkthrough. Exact indicators, commands, timestamps, flags, and answer strings are omitted or sanitized.

## Case Summary

| Field | Value |
| --- | --- |
| Case ID | `LAB-TEMP-001` |
| Environment | Defensive security training lab |
| Severity | High |
| Classification | Malicious document-led workstation compromise |
| Status | Investigation complete |
| Primary user | `LAB-USER-01` |
| Affected endpoint | `LAB-WS-01` |
| Confidence | High |

## Investigation Scope

- Browser download analysis
- Sysmon process and file-event review
- Windows Event Log analysis
- Microsoft Word execution-chain reconstruction
- Command and scripting activity analysis
- DNS and network investigation
- Packet-capture correlation
- Malware behavior assessment

## Documents

- [Incident Report](incident-report.md)
- [Incident Timeline](timeline.md)
- [Evidence Reviewed](evidence-reviewed.md)
- [MITRE ATT&CK Mapping](mitre-mapping.md)
- [Recommendations](recommendations.md)

## Skills Demonstrated

- Sysmon investigation
- Windows event analysis
- PCAP analysis
- Process creation analysis
- DNS investigation
- Full attack-chain reconstruction
- Incident response reporting

## Publication Note

This public report contains no TryHackMe flags, exact room answers, copied write-up content, or procedural solution steps. Challenge-sensitive values are represented as `[REDACTED-*]`.

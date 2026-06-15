# PowerShell Data Staging and Suspicious DNS Activity

## Scenario Overview

A security alert identified an unusual PowerShell process on a Windows workstation. Process telemetry showed PowerShell launching `net.exe` to map a network share, `robocopy.exe` to copy files into a local directory, and `nslookup.exe` to query a suspicious domain.

The sequence was assessed as activity consistent with network-share collection and possible data staging. Suspicious DNS activity occurred afterward, but the available lab evidence did not confirm that data left the environment.

## Case Summary

| Field | Value |
| --- | --- |
| Case ID | `LAB-PS-001` |
| Environment | Isolated Windows security lab |
| Severity | High |
| Classification | Suspicious collection and possible exfiltration preparation |
| Status | Investigation complete |
| Affected host | `LAB-WS02` |
| User | `lab.analyst` |
| Confidence | High for execution and file-copy behavior; low for exfiltration |

## Objective

Demonstrate how process ancestry, command-line telemetry, file-copy behavior, and DNS activity can be correlated without overstating the available evidence.

## Skills Demonstrated

- PowerShell investigation
- Process-tree and parent-child analysis
- Suspicious command-line review
- Network-share access analysis
- Possible data-staging assessment
- DNS activity investigation
- Splunk hunting and timeline reconstruction
- Evidence-based MITRE ATT&CK mapping

## Files Included

- [Incident Report](incident-report.md)
- [Splunk Queries](splunk-queries.md)
- [Process Tree](process-tree.md)
- [MITRE ATT&CK Mapping](mitre-mapping.md)
- [Recommendations](recommendations.md)

## Data Note

All hosts, users, paths, domains, timestamps, and commands are synthetic lab values. The suspicious domain uses the reserved `.example` namespace. No production or sensitive data is included.

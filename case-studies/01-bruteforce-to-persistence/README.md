# Case Study 01: Brute Force to Persistence

## Overview

This lab case study documents an investigation into repeated Windows logon failures against a single account, followed by a successful remote logon and the creation of a new local user.

The activity was assessed as a simulated account compromise followed by an attempt to establish persistence.

## Case Summary

| Field | Value |
| --- | --- |
| Case ID | `LAB-IR-001` |
| Environment | Isolated Windows security lab |
| Severity | High |
| Status | Closed - malicious lab activity confirmed |
| Primary host | `LAB-WS01` |
| Targeted account | `lab.user` |
| Source IP | `198.51.100.24` |
| Created account | `svc_backup_lab` |
| Data source | Windows Security Event Log |

All entity names, timestamps, addresses, and event details in this case study are synthetic lab values. The IP address is from a range reserved for documentation.

## Investigation Scope

1. Identified repeated Event ID `4625` logon failures targeting `lab.user`.
2. Correlated a subsequent Event ID `4624` successful logon from the same source.
3. Identified Event ID `4720`, showing creation of `svc_backup_lab`.
4. Reviewed the sequence, affected entities, logon type, and account-creation context.
5. Classified the activity and developed containment and hardening recommendations.

## Documents

- [Incident Report](incident-report.md)
- [Splunk Queries](splunk-queries.md)
- [MITRE ATT&CK Mapping](mitre-mapping.md)
- [Recommendations](recommendations.md)

## Publication Note

This case study demonstrates an investigation workflow using lab-generated telemetry. It does not represent a real organization, user, system, or security incident.

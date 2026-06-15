# Incident Report: Brute Force to Persistence

## Incident Details

| Field | Value |
| --- | --- |
| Case ID | `LAB-IR-001` |
| Severity | High |
| Classification | Simulated account compromise and persistence |
| Environment | Isolated Windows security lab |
| Detection source | Windows Security Event Log ingested into Splunk |
| Status | Investigation complete |
| Analyst verdict | True positive: simulated malicious activity confirmed |

## Executive Summary

Windows authentication telemetry recorded 27 failed remote logon attempts against `lab.user` from `198.51.100.24`. A successful logon from the same source occurred shortly afterward. The authenticated session was then associated with the creation of the local account `svc_backup_lab` on `LAB-WS01`.

The shared source, targeted account, short event sequence, and unauthorized account creation indicate a simulated password-guessing attack that resulted in account compromise and an attempt to establish persistence. The incident is rated **High** because the actor obtained access and made a security-relevant account change.

## Affected Entities

| Entity Type | Lab Value | Relevance |
| --- | --- | --- |
| Host | `LAB-WS01` | System receiving the logons and local account change |
| Targeted account | `lab.user` | Account targeted and subsequently used successfully |
| Created account | `svc_backup_lab` | Unauthorized local account created after access |
| Source IP | `198.51.100.24` | Documentation-range address representing the source |
| Logon type | `10` | RemoteInteractive logon in this lab scenario |

## Timeline Reconstruction

All timestamps are synthetic and shown in UTC.

| Timestamp | Event ID | Activity |
| --- | --- | --- |
| 2026-05-14 09:12:03 | `4625` | First failed logon for `lab.user` from `198.51.100.24` |
| 2026-05-14 09:12:03-09:15:48 | `4625` | 27 failed logons recorded against the same account |
| 2026-05-14 09:16:21 | `4624` | Successful Logon Type 10 for `lab.user` from the same source |
| 2026-05-14 09:18:07 | `4720` | Local account `svc_backup_lab` created on `LAB-WS01` |
| 2026-05-14 09:22:30 | Analyst action | Lab host isolated and investigation initiated |

## Evidence Reviewed

### Authentication Failures

- Event ID: `4625`
- Host: `LAB-WS01`
- Target account: `lab.user`
- Source address: `198.51.100.24`
- Logon type: `10`
- Count: `27`
- Observed interval: approximately four minutes

### Successful Authentication

- Event ID: `4624`
- Host: `LAB-WS01`
- Target account: `lab.user`
- Source address: `198.51.100.24`
- Logon type: `10`
- Time: `2026-05-14 09:16:21 UTC`

### Local Account Creation

- Event ID: `4720`
- Host: `LAB-WS01`
- Subject account: `lab.user`
- New account: `svc_backup_lab`
- Time: `2026-05-14 09:18:07 UTC`

These are summarized lab event fields, not production log records.

## Analysis

The concentration of failures against one account is consistent with password guessing rather than normal user error. The successful logon originated from the same synthetic source address and occurred 33 seconds after the final failure, materially increasing confidence that the attempts and success were related.

The creation of `svc_backup_lab` less than two minutes after authentication is not part of the lab user's expected activity. Event ID `4720` attributes the change to `lab.user`, linking the account creation to the successful session. A newly created local account can provide an alternate access path if the originally compromised account is reset or disabled.

No conclusion is made about malware execution, privilege escalation, lateral movement, or data access because those behaviors are outside the available evidence. Additional endpoint and network telemetry would be required to assess them.

## MITRE ATT&CK Mapping

The observed behavior maps to password guessing, use of a valid local account, and creation of a local account for persistence. See [MITRE ATT&CK Mapping](mitre-mapping.md) for the evidence rationale and confidence assigned to each technique.

## Analyst Verdict

**True positive: simulated malicious activity confirmed.**

The evidence supports the following sequence:

1. Password-guessing attempts targeted `lab.user`.
2. A guessed or otherwise obtained credential enabled a successful remote logon.
3. The resulting session created a new local account for persistence.

## Containment Recommendations

- Isolate `LAB-WS01` from the lab network.
- Disable `lab.user` and `svc_backup_lab`.
- Reset the targeted account credential and revoke active sessions.
- Preserve relevant Windows Security events for review.
- Search for use of both accounts on other lab systems.

## Remediation Recommendations

- Enforce multi-factor authentication for remote access.
- Review account lockout and authentication throttling controls.
- Restrict remote logon rights to approved users and systems.
- Review local Administrators group membership and other account changes.
- Validate that the host is clean before restoring access.

## Detection Improvements

- Alert on bursts of Event ID `4625` followed by Event ID `4624` for the same account, source, and host.
- Increase alert priority when Event ID `4720` follows suspicious authentication.
- Monitor newly created accounts for subsequent logons or privileged group membership.
- Baseline authorized account creation to support false-positive reduction.

See [Recommendations](recommendations.md) for prioritized actions.

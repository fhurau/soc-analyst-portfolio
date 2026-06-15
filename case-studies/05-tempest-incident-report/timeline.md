# Incident Timeline

Exact challenge timestamps are replaced with relative time. `T0` represents the browser download.

| Relative Time | Evidence Source | Entity | Observed Activity | Analyst Assessment |
| --- | --- | --- | --- | --- |
| `T0` | Browser evidence | `LAB-USER-01` | `[REDACTED-DOCUMENT]` downloaded from `[REDACTED-SOURCE]` | Malicious file delivered to endpoint |
| `T0 + [REDACTED]` | Sysmon process creation | `LAB-WS-01` | Microsoft Word opened the downloaded document | User execution |
| `T0 + [REDACTED]` | Sysmon process creation | `[REDACTED-INTERPRETER]` | Word spawned an unexpected command or script process | Suspicious document-triggered execution |
| `T0 + [REDACTED]` | Command-line telemetry | `LAB-WS-01` | Follow-on command activity was recorded | Possible payload or malware behavior |
| `T0 + [REDACTED]` | Sysmon file event | `[REDACTED-FILE]` | New file created during the execution chain | Staged or supporting artifact |
| `T0 + [REDACTED]` | DNS evidence | `LAB-WS-01` | Query for `[REDACTED-DOMAIN]` observed | Suspicious post-execution name resolution |
| `T0 + [REDACTED]` | Packet capture | `LAB-WS-01` | Connection to `[REDACTED-DESTINATION]` observed | Possible payload or C2 communication |
| `T0 + [REDACTED]` | Correlated evidence | `LAB-WS-01` | Browser, process, file, DNS, and network events aligned | Workstation compromise confirmed |

## Attack Sequence

```text
Browser download
      |
      v
Document opened in Microsoft Word
      |
      v
Command or script process launched
      |
      v
Suspicious process and file activity
      |
      v
DNS resolution and network communication
      |
      v
Endpoint and PCAP correlation
```

## Timeline Notes

- Relative ordering is based on event timestamps across endpoint and network sources.
- Process identifiers and parent-child relationships were used to connect Word to follow-on execution.
- DNS queries were correlated by host and time; a suspicious query alone does not prove C2.
- Browser download evidence establishes delivery, not the social or exploit mechanism used for initial access.
- Exact values are redacted to preserve the training exercise.

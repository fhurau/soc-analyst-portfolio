# Incident Timeline

Exact challenge timestamps are replaced with relative time. `T0` represents delivery of the phishing message.

| Relative Time | Evidence Source | Entity | Observed Activity | Analyst Assessment |
| --- | --- | --- | --- | --- |
| `T0` | Email or SIEM data | `EXEC-USER-01` | Business-themed message delivered with an attachment | Phishing delivery |
| `T0 + [REDACTED]` | Sysmon process creation | `EXEC-WS-01` | User opened `[REDACTED-BUSINESS-DOCUMENT]` | Malicious-file execution |
| `T0 + [REDACTED]` | Sysmon process creation | `[REDACTED-LOLBIN]` | Trusted system binary launched with suspicious arguments | System-binary proxy execution |
| `T0 + [REDACTED]` | Process and file telemetry | `[REDACTED-PAYLOAD]` | Follow-on process or artifact appeared | Multi-stage payload activity |
| `T0 + [REDACTED]` | Command-line telemetry | `EXEC-WS-01` | Credential-related command or access pattern observed | Credential access investigated |
| `T0 + [REDACTED]` | Authentication logs | `[REDACTED-ACCOUNT]` | Authentication involving a new host or source context | Possible credential use |
| `T0 + [REDACTED]` | SIEM and remote-service logs | `[REDACTED-HOST-02]` | Remote connection or execution indicator identified | Possible lateral movement |
| `T0 + [REDACTED]` | File and process telemetry | `[REDACTED-HOST]` | Potential high-volume modification or impact behavior observed | Ransomware-like activity assessed |
| `T0 + [REDACTED]` | Correlated SIEM evidence | Multiple entities | Events aligned across process, identity, host, and time | Multi-stage intrusion confirmed |

## Attack Sequence

```text
Targeted phishing
       |
       v
Malicious attachment opened
       |
       v
Trusted system binary abused
       |
       v
Multi-stage payload execution
       |
       +--> Credential-related activity
       |             |
       |             v
       |      Authentication review
       |             |
       |             v
       |     Possible lateral movement
       |
       v
Possible impact activity assessed
```

## Timeline Notes

- Process identifiers and parent-child relationships were used to order execution events.
- Authentication activity was correlated by account, source, destination, logon context, and time.
- A remote authentication event is not automatically lateral movement; service and destination evidence are required.
- File changes are not classified as ransomware without evidence of encryption or deliberate availability impact.
- Exact event values are redacted to preserve the training exercise.

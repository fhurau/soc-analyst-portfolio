# Incident Timeline

The timeline uses relative time because exact challenge timestamps could disclose room answers. `T0` represents delivery of the phishing email.

| Relative Time | Source | Entity | Observed Activity | Analyst Assessment |
| --- | --- | --- | --- | --- |
| `T0` | Email artifact | `FIN-USER-01` | Invoice-themed email delivered with an attachment | Initial phishing delivery |
| `T0 + [REDACTED]` | Email and attachment evidence | `[REDACTED-ATTACHMENT]` | User accessed or opened the attachment | User interaction enabled execution |
| `T0 + [REDACTED]` | PowerShell logs | `FIN-WS-01` | PowerShell executed a suspicious command sequence | Malicious or unauthorized execution |
| `T0 + [REDACTED]` | PowerShell logs | `FIN-WS-01` | Follow-on command behavior was recorded | Possible payload handling or staged execution |
| `T0 + [REDACTED]` | Packet capture | `FIN-WS-01` | Outbound connection to `[REDACTED-DESTINATION]` | Suspicious post-execution communication |
| `T0 + [REDACTED]` | Correlated evidence | `FIN-WS-01` | Email, endpoint, and network events aligned | Endpoint compromise confirmed |

## Reconstruction

```text
Invoice-themed phishing email
            |
            v
Malicious attachment opened
            |
            v
Suspicious PowerShell execution
            |
            v
Outbound network communication
            |
            v
Cross-source incident confirmation
```

## Analytical Notes

- Relative ordering is supported by timestamps in the reviewed artifacts.
- Exact timestamps, filenames, commands, and destinations are intentionally redacted.
- PowerShell and network events are treated as related because they share host and temporal context.
- Any gap between recorded events represents a telemetry boundary, not proof that no activity occurred.

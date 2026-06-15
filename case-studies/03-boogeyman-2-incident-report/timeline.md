# Incident Timeline

Exact challenge timestamps are replaced with relative time. `T0` represents delivery of the phishing email.

| Relative Time | Evidence Source | Entity | Observed Activity | Analyst Assessment |
| --- | --- | --- | --- | --- |
| `T0` | Phishing email | `HR-USER-01` | Resume-themed message delivered with an attachment | Spearphishing delivery |
| `T0 + [REDACTED]` | Document artifact | `[REDACTED-RESUME-DOCUMENT]` | User opened the attachment | Malicious-file execution initiated |
| `T0 + [REDACTED]` | Document and process evidence | `HR-WS-01` | Macro or embedded script triggered a child process | Suspicious execution chain |
| `T0 + [REDACTED]` | Process tree | `HR-WS-01` | Interpreter or command process launched follow-on activity | Staged execution |
| `T0 + [REDACTED]` | File artifacts | `[REDACTED-PAYLOAD]` | New or modified artifact associated with the process chain | Potential next-stage payload |
| `T0 + [REDACTED]` | Memory image | `HR-WS-01` | Runtime process, command, or connection indicators identified | Volatile evidence corroborated compromise |
| `T0 + [REDACTED]` | Network evidence | `HR-WS-01` | Connection to `[REDACTED-DESTINATION]` observed | Possible C2 or payload-transfer activity |
| `T0 + [REDACTED]` | Correlated evidence | `HR-WS-01` | Email, process, memory, file, and network evidence aligned | Endpoint compromise confirmed |

## Attack Sequence

```text
Resume-themed spearphishing attachment
                  |
                  v
        User opens document
                  |
                  v
       Macro or script execution
                  |
                  v
     Suspicious child-process chain
                  |
                  v
       Staged payload activity
                  |
          +-------+-------+
          |               |
          v               v
   Memory artifacts   Network activity
          |               |
          +-------+-------+
                  |
                  v
       Incident confirmation
```

## Timeline Notes

- Relative ordering is based on timestamps in the reviewed artifacts.
- Exact document names, commands, hashes, addresses, and time values are redacted.
- Process lineage was used to distinguish malicious execution from unrelated system activity.
- Memory artifacts provide runtime context but must be interpreted with process and network evidence.
- Gaps in telemetry are documented as unknowns rather than assumed benign periods.

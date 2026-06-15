# MITRE ATT&CK Mapping

## Confirmed Mappings

| Tactic | Technique | ID | Evidence Rationale | Confidence |
| --- | --- | --- | --- | --- |
| Initial Access | Spearphishing Attachment | [T1566.001](https://attack.mitre.org/techniques/T1566/001/) | An invoice-themed phishing email delivered an attachment that was opened by the targeted finance user. | High |
| Execution | Command and Scripting Interpreter: PowerShell | [T1059.001](https://attack.mitre.org/techniques/T1059/001/) | PowerShell execution logs recorded suspicious command activity following attachment interaction. | High |

## Conditional Mappings

These techniques should be promoted to confirmed only when the underlying private evidence supports the stated behavior.

| Tactic | Technique | ID | Required Evidence | Current Assessment |
| --- | --- | --- | --- | --- |
| Defense Evasion | Obfuscated Files or Information | [T1027](https://attack.mitre.org/techniques/T1027/) | Encoded, encrypted, packed, or otherwise obfuscated content in the attachment, command, or payload | Conditional |
| Command and Control | Application Layer Protocol | [T1071](https://attack.mitre.org/techniques/T1071/) | PCAP evidence showing command-and-control communication over an application-layer protocol | Conditional |

## Attack Flow

```text
Spearphishing Attachment
T1566.001
       |
       v
PowerShell Execution
T1059.001
       |
       +--> Obfuscated Files or Information
       |    T1027, if supported
       |
       v
Application Layer Protocol
T1071, if supported
```

## Mapping Notes

- `T1566.001` is more precise than the parent phishing technique because the initial-access artifact was an email attachment.
- `T1059.001` is used because the endpoint evidence specifically identifies PowerShell.
- `T1027` is not assumed merely because a command is complex; evidence of intentional obfuscation is required.
- `T1071` requires protocol and communication context consistent with command and control. An outbound connection alone is insufficient.
- No persistence, discovery, collection, exfiltration, or lateral-movement techniques are mapped without supporting evidence.
- The mapping describes behavior and does not attribute the incident to a threat actor.

MITRE ATT&CK technique names and identifiers were verified against the live Enterprise ATT&CK site on June 15, 2026.

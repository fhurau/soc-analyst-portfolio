# MITRE ATT&CK Mapping

## Confirmed Mappings

| Tactic | Technique | ID | Evidence Rationale | Confidence |
| --- | --- | --- | --- | --- |
| Initial Access | Spearphishing Attachment | [T1566.001](https://attack.mitre.org/techniques/T1566/001/) | A resume-themed email delivered a malicious document to the targeted HR employee. | High |
| Execution | User Execution: Malicious File | [T1204.002](https://attack.mitre.org/techniques/T1204/002/) | The execution chain began after the user opened the attached document. | High |
| Execution | Command and Scripting Interpreter | [T1059](https://attack.mitre.org/techniques/T1059/) | Macro or embedded-script behavior launched an interpreter or command-execution path. The public evidence does not identify the exact sub-technique. | Medium |

## Conditional Mappings

These mappings require direct support from the underlying private artifacts before being treated as confirmed.

| Tactic | Technique | ID | Required Evidence | Current Assessment |
| --- | --- | --- | --- | --- |
| Defense Evasion | Obfuscated Files or Information | [T1027](https://attack.mitre.org/techniques/T1027/) | Encoded, packed, encrypted, or deliberately obscured document, script, or payload content | Conditional |
| Command and Control | Application Layer Protocol | [T1071](https://attack.mitre.org/techniques/T1071/) | Protocol and traffic behavior consistent with command-and-control communication | Conditional |
| Command and Control | Ingress Tool Transfer | [T1105](https://attack.mitre.org/techniques/T1105/) | Evidence that a tool or payload was transferred from an external system into `HR-WS-01` | Conditional |

## Attack Flow

```text
Spearphishing Attachment
T1566.001
        |
        v
User Execution: Malicious File
T1204.002
        |
        v
Command and Scripting Interpreter
T1059
        |
        +--> Obfuscated Files or Information
        |    T1027, if supported
        |
        +--> Ingress Tool Transfer
        |    T1105, if supported
        |
        v
Application Layer Protocol
T1071, if supported
```

## Mapping Notes

- `T1566.001` is used because the initial-access mechanism was an attached malicious document.
- `T1204.002` reflects the user opening the malicious file.
- `T1059` remains at the parent level because the exact interpreter or scripting language is intentionally withheld. A sub-technique should be used when supported by publishable evidence.
- `T1027` requires proof of intentional obfuscation, not simply a complex macro or script.
- `T1071` requires evidence that application-layer traffic supported command and control.
- `T1105` requires evidence of an inbound payload or tool transfer; staged execution alone is insufficient.
- Memory evidence strengthens the behavioral assessment but is not an ATT&CK technique by itself.
- No persistence, privilege escalation, credential access, lateral movement, collection, or exfiltration behavior is mapped without supporting evidence.

MITRE ATT&CK technique names and identifiers were verified against the live Enterprise ATT&CK site on June 15, 2026.

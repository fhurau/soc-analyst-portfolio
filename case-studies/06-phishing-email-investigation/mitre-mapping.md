# MITRE ATT&CK Mapping

## Confirmed Mapping

| Tactic | Technique | ID | Evidence Rationale | Confidence |
| --- | --- | --- | --- | --- |
| Initial Access | Phishing: Spearphishing Link | [T1566.002](https://attack.mitre.org/techniques/T1566/002/) | The email used urgent social-engineering language and an embedded external link to direct the recipient to an account-verification page. | High |

## Conditional Mappings

| Tactic | Technique | ID | Required Evidence | Current Assessment |
| --- | --- | --- | --- | --- |
| Execution | User Execution: Malicious Link | [T1204.001](https://attack.mitre.org/techniques/T1204/001/) | Evidence that the recipient clicked or otherwise opened the malicious URL | Not observed |
| Command and Control | Application Layer Protocol: Web Protocols | [T1071.001](https://attack.mitre.org/techniques/T1071/001/) | Post-click HTTP or HTTPS traffic used for command-and-control communication | Not observed |

## Analyst Reasoning

- `T1566.002` is confirmed because the delivery mechanism was an email containing a suspicious link.
- `T1204.001` is not mapped as confirmed because the recipient reported the message before any click was observed.
- `T1071.001` is not confirmed because a URL in an email does not establish command and control. Supporting endpoint or network traffic would be required.
- Credential submission is not an ATT&CK technique inferred from the lure alone and was not observed.
- No malware execution, persistence, credential access, or account compromise is claimed.

## Attack Flow

```text
Spearphishing Link
T1566.002
      |
      +--> User Execution: Malicious Link
      |    T1204.001, not observed
      |
      +--> Web Protocols
           T1071.001, not observed
```

MITRE ATT&CK technique names and identifiers were verified against the live Enterprise ATT&CK site on June 15, 2026.

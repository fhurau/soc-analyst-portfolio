# MITRE ATT&CK Mapping

## Confirmed Mappings

| Tactic | Technique | ID | Evidence Rationale | Confidence |
| --- | --- | --- | --- | --- |
| Initial Access | Spearphishing Attachment | [T1566.001](https://attack.mitre.org/techniques/T1566/001/) | A targeted business-themed email delivered the malicious attachment to a high-value user. | High |
| Execution | User Execution: Malicious File | [T1204.002](https://attack.mitre.org/techniques/T1204/002/) | The attack chain began after the user opened the attached file. | High |
| Defense Evasion | System Binary Proxy Execution | [T1218](https://attack.mitre.org/techniques/T1218/) | Sysmon process lineage showed a trusted Windows binary used with suspicious arguments during staged execution. The exact sub-technique is redacted. | High |

## Conditional Mappings

These mappings should be promoted to confirmed only when the private event data directly supports the behavior.

| Tactic | Technique | ID | Required Evidence | Current Assessment |
| --- | --- | --- | --- | --- |
| Credential Access | OS Credential Dumping | [T1003](https://attack.mitre.org/techniques/T1003/) | Access to operating-system credential material, related processes, memory, or registry sources | Conditional |
| Credential Access | Credentials from Password Stores | [T1555](https://attack.mitre.org/techniques/T1555/) | Access to credentials stored by applications, browsers, password managers, or similar stores | Conditional alternative |
| Lateral Movement | Remote Services | [T1021](https://attack.mitre.org/techniques/T1021/) | Correlated remote authentication and service activity showing access or execution on another system | Conditional |
| Impact | Data Encrypted for Impact | [T1486](https://attack.mitre.org/techniques/T1486/) | Direct evidence of adversary-driven file encryption intended to disrupt availability | Conditional |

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
System Binary Proxy Execution
T1218
        |
        +--> Credential Access
        |    T1003 or T1555, if supported
        |
        +--> Remote Services
        |    T1021, if supported
        |
        v
Data Encrypted for Impact
T1486, if supported
```

## Mapping Notes

- `T1566.001` is more precise than the parent phishing technique because the delivery mechanism was an attachment.
- `T1204.002` reflects the user's opening of the malicious file.
- `T1218` is mapped at the parent level because the public report does not identify the exact trusted binary. A sub-technique should be selected when publishable evidence supports it.
- `T1003` and `T1555` are alternatives, not interchangeable labels. The correct mapping depends on the credential source accessed.
- `T1021` requires remote-service evidence in addition to authentication.
- `T1486` requires direct evidence of encryption intended to disrupt availability; suspicious file changes alone are insufficient.
- SIEM searches and Sysmon events are evidence sources, not ATT&CK techniques.
- No actor attribution is made.

MITRE ATT&CK technique names and identifiers were verified against the live Enterprise ATT&CK site on June 15, 2026.

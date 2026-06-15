# MITRE ATT&CK Mapping

## Confirmed Mappings

| Tactic | Technique | ID | Evidence Rationale | Confidence |
| --- | --- | --- | --- | --- |
| Execution | Command and Scripting Interpreter: PowerShell | [T1059.001](https://attack.mitre.org/techniques/T1059/001/) | `powershell.exe` launched the network-share, file-copy, and DNS utilities. | High |
| Collection | Data from Network Shared Drive | [T1039](https://attack.mitre.org/techniques/T1039/) | `net.exe` mapped a network share and `robocopy.exe` copied selected files from that share. | High |

## Assessed and Conditional Mappings

| Tactic | Technique | ID | Evidence Required or Rationale | Current Assessment |
| --- | --- | --- | --- | --- |
| Collection | Data Staged: Local Data Staging | [T1074.001](https://attack.mitre.org/techniques/T1074/001/) | Files were copied into a centralized local directory; intent to stage for exfiltration is plausible but not independently confirmed. | Possible - Medium confidence |
| Command and Control | Application Layer Protocol: DNS | [T1071.004](https://attack.mitre.org/techniques/T1071/004/) | Repeated or encoded DNS traffic carrying commands or data would be required. One lookup is insufficient. | Not confirmed |
| Exfiltration | Exfiltration Over Alternative Protocol: Exfiltration Over Unencrypted Non-C2 Protocol | [T1048.003](https://attack.mitre.org/techniques/T1048/003/) | Evidence of data transmitted over DNS or another non-C2 protocol would be required. | Not observed |

## Attack Flow

```text
PowerShell Execution
T1059.001
      |
      v
Data from Network Shared Drive
T1039
      |
      v
Possible Local Data Staging
T1074.001
      |
      +--> Suspicious DNS Activity
      |    T1071.004, not confirmed
      |
      +--> Possible Exfiltration
           T1048.003, not observed
```

## Mapping Notes

- `T1059.001` is confirmed because PowerShell was directly observed.
- `T1039` is confirmed because files were copied from a mapped network share.
- `T1074.001` is assessed as possible because the destination resembles a local staging location, but intent is not directly observable.
- `T1071.004` requires DNS to carry command-and-control content or signaling. A single lookup does not meet that threshold.
- `T1048.003` is not confirmed because no outbound data transfer was observed.
- Drive mapping alone is not mapped to lateral movement; no remote execution was shown.
- `nslookup.exe` alone is not sufficient evidence for a discovery or C2 technique.

MITRE ATT&CK technique names and identifiers were verified against the live Enterprise ATT&CK site on June 15, 2026.

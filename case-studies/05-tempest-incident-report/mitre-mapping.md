# MITRE ATT&CK Mapping

## Confirmed Mappings

| Tactic | Technique | ID | Evidence Rationale | Confidence |
| --- | --- | --- | --- | --- |
| Execution | User Execution: Malicious File | [T1204.002](https://attack.mitre.org/techniques/T1204/002/) | The user opened the downloaded malicious document in Microsoft Word. | High |
| Execution | Command and Scripting Interpreter | [T1059](https://attack.mitre.org/techniques/T1059/) | Sysmon process lineage showed the document launching a command or scripting interpreter. The exact sub-technique is redacted. | High |

## Initial Access Assessment

The browser download establishes delivery but does not identify the initial-access mechanism by itself.

| Candidate Technique | ID | Evidence Required | Current Assessment |
| --- | --- | --- | --- |
| Phishing | [T1566](https://attack.mitre.org/techniques/T1566/) | Email, message, or other social-delivery evidence that directed the user to the document | Unresolved |
| Drive-by Compromise | [T1189](https://attack.mitre.org/techniques/T1189/) | Evidence of malicious or compromised web content, browser exploitation, or equivalent drive-by behavior | Unresolved |

## Conditional Mappings

| Tactic | Technique | ID | Required Evidence | Current Assessment |
| --- | --- | --- | --- | --- |
| Defense Evasion | Masquerading | [T1036](https://attack.mitre.org/techniques/T1036/) | Evidence that the document, process, path, or metadata was deliberately made to appear legitimate | Conditional |
| Command and Control | Application Layer Protocol | [T1071](https://attack.mitre.org/techniques/T1071/) | Application-layer communication shown to support command and control | Conditional |
| Command and Control | Application Layer Protocol: DNS | [T1071.004](https://attack.mitre.org/techniques/T1071/004/) | DNS used to exchange commands, payload data, or C2 messages rather than ordinary resolution | Conditional |

## Attack Flow

```text
Initial Access
T1566 or T1189, unresolved
          |
          v
User Execution: Malicious File
T1204.002
          |
          v
Command and Scripting Interpreter
T1059
          |
          +--> Masquerading
          |    T1036, if supported
          |
          v
Application Layer Protocol
T1071 or T1071.004, if supported
```

## Mapping Notes

- `T1204.002` reflects the user opening the malicious document.
- `T1059` remains at the parent level because the public report does not identify the command or scripting interpreter.
- `T1566` requires evidence of phishing delivery; browser history alone is insufficient.
- `T1189` requires malicious web content or client-side exploitation context; a manual download alone is insufficient.
- `T1036` requires evidence of intentional disguise, not merely a business-oriented filename.
- `T1071` requires application-layer traffic serving a command-and-control purpose.
- `T1071.004` is appropriate only if DNS carried C2 content or signaling. A DNS lookup preceding a connection is not enough.
- Sysmon, Windows events, browser artifacts, and PCAP are evidence sources rather than ATT&CK techniques.
- No actor attribution is made.

MITRE ATT&CK technique names and identifiers were verified against the live Enterprise ATT&CK site on June 15, 2026.

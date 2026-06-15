# Incident Report: Multi-Stage Intrusion

## Incident Details

| Field | Value |
| --- | --- |
| Case ID | `LAB-BM3-001` |
| Severity | High |
| Classification | Multi-stage endpoint compromise |
| Status | Investigation complete |
| Environment | Defensive security training lab |
| Data sources | SIEM, Sysmon, process, command-line, authentication, and network telemetry |
| Analyst confidence | High |

## Executive Summary

A high-value employee received a phishing email containing a malicious attachment disguised as a legitimate business document. After the file was opened on `EXEC-WS-01`, SIEM telemetry recorded an abnormal process chain involving a trusted Windows system binary and subsequent staged payload execution.

The investigation expanded to credential-related activity, authentication events, potential remote-service use, and possible impact behavior. The evidence confirmed phishing-led endpoint compromise and system-binary proxy execution. Credential access, lateral movement, and ransomware-like impact were treated as high-priority investigative hypotheses unless supported by direct event evidence.

The incident was rated **High** because a high-value user's endpoint was compromised and multi-stage execution was confirmed. Credential access, lateral movement, and business impact would justify escalation only if corroborating evidence confirmed those behaviors.

## Affected Entities

| Entity Type | Sanitized Value | Relevance |
| --- | --- | --- |
| User | `EXEC-USER-01` | High-value employee targeted by the phishing message |
| Initial endpoint | `EXEC-WS-01` | Host on which the malicious attachment was executed |
| Secondary host | `[REDACTED-HOST-02]` | System reviewed for possible lateral activity |
| Attachment | `[REDACTED-BUSINESS-DOCUMENT]` | Initial malicious file |
| System binary | `[REDACTED-LOLBIN]` | Trusted binary used in the suspicious execution chain |
| Payload | `[REDACTED-PAYLOAD]` | Follow-on artifact associated with staged execution |
| Account | `[REDACTED-ACCOUNT]` | Identity reviewed during credential and authentication analysis |

## Detection and Triage

The investigation began with suspicious process activity associated with a high-value user's endpoint. SIEM triage focused on:

- The process responsible for opening the attachment
- Unexpected child processes and command-line arguments
- Use of trusted Windows binaries outside normal administrative patterns
- File creation and staged payload activity
- Access to credential-related processes, stores, or files
- Authentication events involving new source and destination combinations
- Remote-service indicators between systems
- File modification or encryption patterns associated with impact

The alert was escalated after the process lineage connected document execution to trusted-binary abuse and follow-on payload activity.

## Evidence Summary

### SIEM and Sysmon Evidence

ELK/Kibana-style searches and Sysmon process creation events established the execution sequence on `EXEC-WS-01`. Parent image, child image, command line, user, process identifiers, hashes, and timestamps were used to reconstruct the chain.

### Attachment and Execution Evidence

The initial file used a legitimate business-document pretext. User interaction was followed by execution involving `[REDACTED-LOLBIN]`, which operated outside its expected baseline and participated in the next stage of the attack.

### Credential-Related Evidence

Process and command-line telemetry was reviewed for access to operating-system credentials or password stores. Authentication records were then examined for activity that could indicate use of obtained credentials. Exact artifacts and account values are withheld.

### Lateral Movement Evidence

The investigation reviewed remote authentication, destination hosts, remote-service activity, and process creation on potential secondary systems. These events were assessed for shared account, source, destination, and time context.

### Impact Evidence

File and process telemetry was reviewed for high-volume modification, suspicious extensions, deletion of recovery options, encryption tooling, or other ransomware-like behavior. Potential impact indicators were not treated as confirmed encryption without direct supporting evidence.

## Analysis

The initial phishing lure targeted an employee whose access and organizational role increased the potential impact of compromise. Opening the attachment provided the user action needed to begin execution.

Sysmon process creation data showed an abnormal lineage from the document context into a trusted Windows system binary. The binary's command line and descendants were inconsistent with normal business use, supporting system-binary proxy execution. Follow-on processes and file activity demonstrated that the intrusion progressed through multiple stages.

Credential-related telemetry was investigated because activity later in the sequence could enable access beyond the initial host. Authentication and remote-service events were correlated to determine whether the same identity or source context appeared on another system. Possible impact activity was assessed separately to avoid equating suspicious file behavior with confirmed ransomware execution.

The reconstructed attack chain was:

1. Phishing delivery to a high-value user.
2. User opening a malicious business-themed attachment.
3. Trusted system binary used for proxy execution.
4. Multi-stage payload and command-line activity.
5. Credential-related behavior investigated.
6. Authentication and remote-service indicators reviewed.
7. Potential encryption or impact behavior assessed.

The public evidence confirms compromise and staged execution. Credential dumping, password-store access, lateral movement, and data encryption remain conditional unless the underlying event set directly demonstrates those behaviors.

## Timeline Reconstruction

The reconstructed sequence traces phishing delivery, malicious-file execution, trusted-binary abuse, staged payload activity, credential-related investigation, possible remote-service activity, and impact assessment. See [Incident Timeline](timeline.md).

## Evidence Reviewed

The investigation correlated SIEM and Kibana data, Sysmon process creation, command lines, attachment execution, authentication events, remote-service indicators, and file-impact telemetry. See [Evidence Reviewed](evidence-reviewed.md).

## MITRE ATT&CK Mapping

Confirmed behavior maps to spearphishing attachment, malicious-file user execution, and system-binary proxy execution. Credential access, remote services, and encryption for impact remain conditional. See [MITRE ATT&CK Mapping](mitre-mapping.md).

## Impact Assessment

| Impact Area | Assessment |
| --- | --- |
| Initial endpoint integrity | Compromised |
| High-value user exposure | Confirmed endpoint exposure; credential exposure requires validation |
| Additional hosts | Potentially affected; depends on lateral-movement evidence |
| Credential compromise | Suspected; technique depends on the accessed source |
| Business availability | At risk due to possible impact-stage activity |
| Data encryption | Not confirmed in the public evidence |
| Overall risk | High |

## Analyst Verdict

**True positive: phishing-led, multi-stage endpoint compromise.**

Confidence is **High** for the initial access, user execution, trusted-binary abuse, and staged payload activity. Confidence for credential access, lateral movement, and impact depends on the specific private telemetry supporting each behavior. No threat-actor attribution is made.

## Containment Recommendations

- Isolate `EXEC-WS-01` and any host with corroborated lateral activity.
- Disable or restrict affected accounts and revoke active sessions.
- Preserve SIEM, Sysmon, authentication, endpoint, file, and network evidence.
- Quarantine the phishing message and malicious attachment.
- Block validated file, domain, URL, address, and certificate indicators.
- Hunt for the same process lineage, commands, payloads, accounts, and remote-service activity.
- Activate ransomware containment procedures if encryption behavior is confirmed.

## Remediation Recommendations

- Rebuild affected endpoints when integrity cannot be established.
- Rotate exposed credentials, tokens, certificates, and secrets.
- Restrict remote services and workstation-to-workstation communication.
- Restore affected data only from verified clean backups.
- Validate containment across endpoint, identity, and network telemetry.

## Detection Improvements

- Correlate inbound attachments with suspicious process ancestry.
- Alert on trusted Windows binaries with uncommon parents, arguments, paths, or network behavior.
- Correlate credential-related activity with new authentication and remote-service events.
- Detect high-volume file changes, recovery inhibition, and other ransomware-like behavior.

See [Recommendations](recommendations.md) for prioritized hardening and recovery actions.

## Scope and Publication Limitations

This is a spoiler-safe portfolio report, not a solution guide. Exact timestamps, filenames, hashes, commands, account names, hosts, indicators, flags, and challenge-answer values are intentionally excluded.

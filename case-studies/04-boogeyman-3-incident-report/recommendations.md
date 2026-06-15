# Recommendations

## Immediate Containment

| Priority | Action | Purpose |
| --- | --- | --- |
| Critical | Isolate `EXEC-WS-01` and any host with corroborated lateral activity. | Stop payload execution and limit spread. |
| Critical | Disable or restrict affected accounts and revoke active sessions. | Prevent continued use of potentially exposed credentials. |
| Critical | Activate ransomware containment procedures if encryption is confirmed. | Protect unaffected systems and preserve business availability. |
| High | Quarantine the phishing email and attachment across all mailboxes. | Prevent further execution. |
| High | Preserve SIEM, Sysmon, endpoint, identity, file, and network evidence. | Support scoping and defensible remediation. |
| High | Block validated file, domain, URL, address, and certificate indicators. | Disrupt known attack infrastructure. |

## Investigation and Scoping

- Hunt for the attachment, hashes, commands, trusted-binary pattern, and staged payload across all endpoints.
- Search authentication telemetry for the affected accounts before and after initial compromise.
- Review remote-service events and destination-host process creation for lateral movement.
- Determine whether credential material was accessed and identify the source.
- Review privileged group changes, service creation, scheduled tasks, autoruns, and security-control tampering.
- Search for file-encryption patterns, ransom notes, recovery-inhibition commands, and backup impact.
- Identify the earliest and latest supported malicious events before declaring containment.

## SIEM and Telemetry Improvements

- Centralize Sysmon process creation, file, network, and registry telemetry.
- Retain parent process, process ID, parent process ID, command line, hashes, user, integrity level, and host fields.
- Ingest authentication, remote-service, endpoint, DNS, proxy, firewall, and email telemetry into the SIEM.
- Normalize timestamps and entity fields for cross-source correlation.
- Maintain sufficient retention to investigate delayed or multi-stage intrusions.

## Detection Improvements

- Correlate inbound attachments with document execution and suspicious child processes.
- Alert on trusted Windows binaries launched with uncommon parents, arguments, file paths, or network behavior.
- Detect multi-stage chains using process ancestry rather than isolated process names.
- Monitor access to credential-related processes, registry locations, browser stores, and password-store files.
- Correlate suspicious credential activity with new remote authentication and service execution.
- Detect rapid file renames, extension changes, high-volume writes, recovery inhibition, and ransomware-note creation.
- Tune detections against approved administrative tools and deployment systems.

## Identity and Lateral Movement Controls

- Require phishing-resistant MFA for high-value and privileged users.
- Use separate administrative accounts and privileged-access workstations.
- Restrict remote services to approved users, hosts, and management paths.
- Apply local administrator password management and prevent credential reuse.
- Segment high-value systems and limit workstation-to-workstation communication.
- Review service accounts for interactive use and excessive privileges.

## Endpoint and Email Hardening

- Sandbox high-risk attachments and block unnecessary executable or script-capable formats.
- Enforce Protected View and restrict active content from internet-originated files.
- Use application control and attack-surface-reduction rules against risky document child processes.
- Constrain trusted binaries that are not required for normal business operations.
- Enable tamper protection and behavioral ransomware prevention.
- Maintain tested offline or immutable backups.

## Recovery and Validation

- Rebuild systems whose integrity cannot be established.
- Rotate exposed credentials, tokens, certificates, and secrets.
- Restore data only from verified clean backups.
- Validate containment through endpoint, identity, and network hunting.
- Test new detections with authorized simulations of the generalized behavior.
- Monitor high-value users and restored systems for recurrence.

## Portfolio Note

These recommendations are based on generalized incident evidence. Exact indicators, SIEM queries, and challenge-specific response details are intentionally omitted.

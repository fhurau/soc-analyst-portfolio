# Recommendations

## Immediate Containment

| Priority | Action | Purpose |
| --- | --- | --- |
| Critical | Isolate `LAB-WS02` while preserving endpoint evidence. | Stop further collection or transfer activity. |
| Critical | Disable or restrict `lab.analyst` pending account review. | Prevent continued unauthorized use. |
| High | Terminate the suspicious PowerShell process tree. | Stop active child processes. |
| High | Disconnect the mapped `Z:` drive. | Remove access to the network share. |
| High | Preserve Sysmon, PowerShell, file, DNS, proxy, firewall, and flow logs. | Support scoping and evidence-based conclusions. |

## Account Review

- Review recent logons, session activity, and privilege use for `lab.analyst`.
- Confirm whether the account owner initiated the commands.
- Identify authentication to `LAB-FS01` and other systems during the incident window.
- Reset credentials and revoke sessions if account compromise is confirmed.
- Review group membership and access rights for excessive privileges.

## Host Isolation and Remediation

- Preserve process, command-line, and file metadata before cleanup.
- Remove unauthorized staged files after evidence collection.
- Hunt for scripts, scheduled tasks, services, autoruns, and additional tooling.
- Rebuild or restore the host if integrity cannot be established.
- Monitor the restored endpoint for recurrence.

## Network Share Access Review

- Identify files accessed and copied from `\\LAB-FS01\FinanceArchive`.
- Review share permissions and access-control lists.
- Confirm whether `lab.analyst` required access to the repository.
- Search for similar drive mappings and bulk copy activity from other hosts.
- Apply least privilege and separate administrative access where appropriate.

## DNS, Proxy, and Network Review

- Review DNS responses and repeated queries for `sync-gateway.example`.
- Search proxy, firewall, and flow telemetry for connections following the lookup.
- Compare outbound byte volume with the copied file volume.
- Look for encoded DNS labels, beacon intervals, or unusual query types.
- Do not classify DNS C2 or exfiltration without supporting traffic evidence.

## Detection Improvements

- Alert when PowerShell spawns `net.exe`, `robocopy.exe`, or `nslookup.exe`.
- Correlate mapped-drive creation with bulk file copying.
- Detect copies from network shares into temporary, public, hidden, or uncommon local directories.
- Increase severity when suspicious staging is followed by DNS or outbound network activity.
- Baseline legitimate backup, migration, and administrative use of Robocopy.
- Retain process ancestry, full command lines, file events, and network metadata.

## Hardening Recommendations

- Enable PowerShell Script Block Logging, Module Logging, and transcription where appropriate.
- Apply constrained language mode or application control where operationally feasible.
- Restrict access to sensitive shares by user, host, and business need.
- Use endpoint controls to monitor or restrict high-risk administrative utilities.
- Segment file servers and apply egress filtering to workstations.
- Maintain centralized DNS, proxy, firewall, and endpoint telemetry.

## Recovery and Validation

- Confirm that the network drive is disconnected.
- Verify that staged copies and unauthorized scripts are removed.
- Confirm that no related outbound transfer occurred.
- Test correlation detections with safe, authorized simulations.
- Document residual risk and the evidence supporting case closure.

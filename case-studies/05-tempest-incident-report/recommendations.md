# Recommendations

## Immediate Containment

| Priority | Action | Purpose |
| --- | --- | --- |
| Critical | Isolate `LAB-WS-01` while preserving endpoint and network evidence. | Stop follow-on activity and external communication. |
| High | Quarantine the malicious document and related files. | Prevent further execution and preserve artifacts. |
| High | Block validated download, DNS, domain, URL, and address indicators. | Disrupt known delivery and communication paths. |
| High | Secure `LAB-USER-01` and invalidate sessions if exposure cannot be excluded. | Reduce identity risk associated with the compromised host. |
| High | Preserve browser, Sysmon, Windows event, DNS, proxy, firewall, and PCAP data. | Support investigation and scoping. |

## Investigation and Scoping

- Search for the same download source, document hash, file path, and filename across endpoints.
- Hunt for the Word-to-interpreter process relationship and related command patterns.
- Identify all files created or modified by the suspicious process chain.
- Correlate DNS queries and outbound connections with process and user context.
- Determine whether network traffic represented payload transfer, command and control, or unrelated activity.
- Review the affected account for anomalous authentication or access.
- Assess persistence, privilege escalation, credential access, lateral movement, collection, and exfiltration before closure.

## Endpoint and Browser Controls

- Enable browser reputation, download scanning, and safe-browsing protections.
- Restrict downloads from uncategorized or newly observed domains where operationally appropriate.
- Enforce Protected View and block active content from internet-originated documents.
- Use attack-surface-reduction rules to prevent Office applications from creating risky child processes.
- Apply application control to script interpreters and commonly abused utilities.
- Ensure endpoint protection captures process ancestry, command lines, file events, and network connections.

## DNS and Network Controls

- Centralize DNS, proxy, firewall, and network-security telemetry.
- Block validated malicious domains and destinations at appropriate control points.
- Monitor newly registered, low-reputation, algorithmic, or unusually queried domains.
- Correlate DNS resolution with the initiating process where telemetry supports it.
- Restrict unnecessary outbound protocols and apply egress filtering.
- Inspect application-layer traffic according to legal, privacy, and operational requirements.

## Logging and Detection Engineering

- Deploy and tune Sysmon to capture process creation, network connections, DNS queries, and file creation.
- Retain parent image, child image, command line, hashes, user, process IDs, and destination fields.
- Alert when Microsoft Word spawns command shells, script interpreters, or unusual binaries.
- Correlate browser downloads with subsequent document execution and child-process activity.
- Detect new files created by suspicious descendants of Office applications.
- Correlate suspicious endpoint execution with DNS and network activity in a short time window.
- Treat DNS C2 detections separately from ordinary malicious-domain resolution.

## Recovery and Validation

- Rebuild or restore the endpoint if integrity cannot be established.
- Rotate credentials and secrets accessible from the affected system.
- Confirm that malicious files, processes, services, tasks, and autoruns are absent.
- Validate new controls and detections with safe, authorized simulations.
- Monitor the restored endpoint and user for recurrence.

## Portfolio Note

These recommendations are based on generalized incident evidence. Exact indicators, commands, and challenge-specific response details are intentionally omitted.

# Recommendations

## Immediate Containment

| Priority | Action | Purpose |
| --- | --- | --- |
| Critical | Isolate `HR-WS-01` while preserving volatile evidence. | Stop follow-on activity and retain memory and connection context. |
| Critical | Quarantine the phishing message and resume attachment across all mailboxes. | Prevent additional document execution. |
| High | Capture memory and relevant endpoint state before destructive remediation. | Preserve runtime processes, commands, modules, and network artifacts. |
| High | Block validated email, file, domain, URL, and address indicators. | Disrupt known delivery and communication paths. |
| High | Secure `HR-USER-01` and invalidate active sessions if exposure cannot be excluded. | Reduce identity risk associated with the compromised endpoint. |

## Investigation and Scoping

- Search the mail environment for matching sender, subject, attachment, and delivery characteristics.
- Hunt for the document hash, script behavior, process lineage, payload artifacts, and network indicators.
- Review whether the same parent-child process relationships occurred on other endpoints.
- Correlate memory findings with EDR, file-system, DNS, proxy, firewall, and authentication telemetry.
- Determine whether staged files were downloaded, decoded, injected, or executed.
- Assess persistence, privilege escalation, credential access, lateral movement, and data access before closure.

## Email and Document Controls

- Detonate high-risk documents and archives in a sandbox before delivery.
- Block or quarantine macro-enabled documents from untrusted external sources where business requirements allow.
- Enforce Protected View and prevent users from enabling active content from internet-originated documents.
- Use SPF, DKIM, and DMARC with monitored enforcement.
- Add external-sender warnings and role-specific phishing training for recruiting and HR teams.

## Endpoint Hardening

- Use attack-surface-reduction rules to block Office applications from creating child processes where appropriate.
- Restrict macro execution to trusted, signed, and approved content.
- Apply application control to script interpreters and commonly abused utilities.
- Enable enhanced command-line, process creation, script, and module logging.
- Ensure EDR captures process ancestry, file writes, network connections, and memory-relevant telemetry.
- Apply least privilege to limit the impact of user-triggered code execution.

## Detection Improvements

- Alert when document applications spawn script interpreters, command shells, or unusual binaries.
- Correlate inbound attachments with child-process creation and new outbound communication.
- Detect suspicious macro or script patterns after tuning against approved business automation.
- Monitor for newly written executables or scripts launched shortly after document opening.
- Correlate suspicious process lineage with external DNS, HTTP, HTTPS, or other application-layer traffic.
- Detect likely ingress transfer only when network and file evidence show a payload entering the endpoint.

## Memory and Forensic Readiness

- Maintain a documented process for memory acquisition on high-priority endpoints.
- Synchronize system clocks and preserve process, file, network, and identity telemetry.
- Retain sufficient EDR and network history to reconstruct staged attacks.
- Record forensic collection hashes and chain-of-custody details for real incidents.

## Recovery and Validation

- Rebuild or restore the endpoint if system integrity cannot be established.
- Rotate credentials and secrets accessible from the affected host.
- Confirm that malicious files, processes, autoruns, services, and scheduled tasks are absent.
- Validate new controls and detections with safe, authorized simulations.
- Monitor the restored user and endpoint for recurrence.

## Portfolio Note

The recommendations are based on generalized evidence and defensible incident-response practice. Challenge-specific indicators and solution details are intentionally omitted.

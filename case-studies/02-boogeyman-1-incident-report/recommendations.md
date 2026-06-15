# Recommendations

## Immediate Containment

| Priority | Action | Purpose |
| --- | --- | --- |
| Critical | Isolate `FIN-WS-01` while preserving forensic evidence. | Stop further communication and limit incident impact. |
| Critical | Quarantine the phishing email and attachment across all mailboxes. | Prevent additional user interaction. |
| High | Block validated malicious domains, URLs, addresses, and file hashes. | Disrupt known delivery and communication paths. |
| High | Secure `FIN-USER-01` and invalidate active sessions if exposure cannot be excluded. | Reduce risk from possible credential access. |
| High | Preserve email, endpoint, PowerShell, DNS, proxy, and packet-capture evidence. | Support investigation, scoping, and lessons learned. |

## Investigation and Scoping

- Search the mail environment for matching sender, subject, attachment, hash, and delivery characteristics.
- Hunt for the same PowerShell execution pattern on other endpoints.
- Review DNS, proxy, firewall, and EDR data for communication with validated indicators.
- Identify child processes, downloaded files, and follow-on commands associated with PowerShell.
- Review the affected account for unusual authentication or mailbox activity.
- Determine whether persistence, credential access, lateral movement, or data access occurred before closing the incident.

## Email Security

- Enforce SPF, DKIM, and DMARC with monitored policy alignment.
- Detonate or deeply inspect high-risk attachments in a sandbox.
- Block unnecessary executable, script, archive, and macro-enabled attachment types.
- Add contextual warnings for external messages and suspicious sender patterns.
- Provide role-relevant phishing training for teams that regularly process invoices.

## Endpoint Controls

- Enable PowerShell Script Block Logging, Module Logging, and transcription where appropriate.
- Forward PowerShell logs to the SIEM with sufficient retention.
- Use application control and attack-surface-reduction rules to restrict risky child-process and script behavior.
- Apply least privilege so standard users cannot make unnecessary system-level changes.
- Ensure EDR prevention and behavioral monitoring cover script interpreters and downloaded content.

## Detection Improvements

- Correlate inbound messages containing attachments with subsequent script-interpreter execution.
- Alert when Office or archive-handling processes spawn PowerShell unexpectedly.
- Detect encoded or obfuscated PowerShell only after tuning for legitimate administrative use.
- Correlate suspicious PowerShell activity with new outbound DNS, HTTP, HTTPS, or other application-layer traffic.
- Maintain an approved-administration baseline to reduce false positives without suppressing novel behavior.

## Recovery and Validation

- Reimage or restore the endpoint if system integrity cannot be established.
- Rotate credentials and secrets exposed to the affected host.
- Confirm that malicious artifacts and persistence mechanisms are absent.
- Verify that blocked indicators and new detections trigger during controlled testing.
- Monitor the restored user and endpoint for recurrence.

## Portfolio Note

These recommendations are based on the generalized incident evidence. Exact indicators and challenge-specific remediation details are intentionally omitted.

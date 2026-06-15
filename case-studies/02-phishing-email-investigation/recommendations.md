# Recommendations

## Immediate Containment

| Priority | Action | Purpose |
| --- | --- | --- |
| High | Quarantine the reported message. | Prevent user interaction and preserve the artifact. |
| High | Search for and remove matching messages from other mailboxes. | Limit campaign exposure. |
| High | Block validated sender and destination domains at email, DNS, proxy, and web controls. | Disrupt known delivery and access paths. |
| Medium | Preserve the original message and headers. | Support investigation and future correlation. |
| Medium | Confirm whether the recipient clicked the URL or submitted information. | Determine whether escalation is required. |

## User Remediation

- Advise the recipient not to interact with the message.
- Confirm that no credentials, payment details, or sensitive information were submitted.
- Reset credentials and revoke active sessions only if interaction or exposure is confirmed.
- Review recent authentication activity if the user clicked the link.
- Thank the user for reporting the email promptly to reinforce reporting behavior.

## Email Security Control Improvements

- Enforce SPF, DKIM, and DMARC with monitored policy alignment.
- Enable anti-impersonation and lookalike-domain protections.
- Use URL rewriting and time-of-click inspection.
- Add external-sender labels where appropriate.
- Detonate or inspect linked content in a controlled environment.
- Block or warn on newly observed and low-reputation domains according to risk policy.

## Detection Improvements

- Detect sender, `Reply-To`, and URL-domain mismatches.
- Alert on authentication failures combined with urgent account-verification language.
- Create detections for messages containing credential-harvesting terms and external URLs.
- Correlate user-reported phishing with mail-gateway, DNS, proxy, and identity telemetry.
- Track recurring subjects, message identifiers, sender infrastructure, and URL paths.
- Prefer behavioral detections alongside short-lived IOC blocks.

## Awareness Training

- Train users to verify urgent financial or account requests through a trusted channel.
- Emphasize that HTTPS and familiar branding do not prove legitimacy.
- Encourage reporting before clicking links or replying.
- Use role-relevant simulations for finance, HR, and other frequently targeted teams.
- Share sanitized lessons learned without exposing recipient identity.

## Recovery and Validation

- Confirm that all identified messages were quarantined or removed.
- Verify blocks at the mail and web-control layers.
- Confirm that the user account shows no suspicious authentication.
- Test the reporting and escalation workflow with a safe simulation.
- Document tuning decisions and false-positive considerations.

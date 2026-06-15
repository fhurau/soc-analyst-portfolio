# Recommendations

## Immediate Containment

| Priority | Action | Purpose |
| --- | --- | --- |
| Critical | Isolate the affected host while preserving evidence. | Limit continued access and prevent additional activity. |
| Critical | Disable the compromised and newly created accounts. | Remove both the initial and persistence access paths. |
| Critical | Reset credentials and revoke active sessions or tokens. | Invalidate credentials and existing authenticated access. |
| High | Block the source indicator where appropriate. | Reduce repeated access attempts while broader investigation continues. |
| High | Preserve Windows Security logs and relevant endpoint telemetry. | Support scoping, root-cause analysis, and lessons learned. |

## Investigation and Scoping

- Search for Event IDs `4624` and `4625` involving the affected account across all available hosts.
- Search for Event ID `4720` and other account-management events near the incident window.
- Review additions to privileged local or domain groups, including Event IDs `4732` and `4728` where applicable.
- Check endpoint telemetry for processes, commands, services, scheduled tasks, and remote-access activity after the successful logon.
- Determine whether the same credential was reused on other systems.
- Confirm the source address against approved remote-access infrastructure.

## Remediation and Recovery

- Remove unauthorized accounts and configuration changes.
- Rebuild or restore the host if investigation cannot establish system integrity.
- Rotate any credentials exposed or stored on the affected host.
- Validate local accounts, remote logon permissions, and local Administrators membership.
- Increase monitoring during restoration and document the recovery decision.

## Preventive Controls

- Require multi-factor authentication for remote access and privileged actions.
- Enforce strong password controls and screen passwords against known-compromised values.
- Configure account lockout or adaptive authentication controls with denial-of-service risk considered.
- Restrict Remote Desktop and other management services to approved network paths.
- Apply least privilege and remove unnecessary local administrative rights.
- Use managed local administrator credentials rather than shared static passwords.

## Detection Improvements

- Alert when repeated Event ID `4625` failures are followed by Event ID `4624` for the same account, source, and host.
- Increase severity when Event ID `4720` follows suspicious authentication.
- Monitor new accounts for subsequent logons and privileged group additions.
- Baseline expected account creation by authorized administrators and management tools.
- Tune thresholds by account type, host role, and known administrative source.

## Validation

After remediation, confirm that:

- Both affected lab accounts are disabled or secured as intended.
- No unauthorized local accounts or privileged memberships remain.
- Existing sessions are invalidated.
- The source can no longer authenticate through the tested path.
- Correlation searches detect a controlled replay of the lab scenario.

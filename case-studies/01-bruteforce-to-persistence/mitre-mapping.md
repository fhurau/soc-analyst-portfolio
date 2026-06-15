# MITRE ATT&CK Mapping

## Technique Mapping

| Tactic | Technique | ID | Evidence and Rationale | Confidence |
| --- | --- | --- | --- | --- |
| Credential Access | Brute Force: Password Guessing | [T1110.001](https://attack.mitre.org/techniques/T1110/001/) | Repeated Event ID `4625` failures targeted one account before a successful authentication. | High |
| Initial Access / Persistence | Valid Accounts: Local Accounts | [T1078.003](https://attack.mitre.org/techniques/T1078/003/) | The successful Event ID `4624` used the targeted local account in the lab scenario. | High |
| Persistence | Create Account: Local Account | [T1136.001](https://attack.mitre.org/techniques/T1136/001/) | Event ID `4720` recorded creation of `svc_backup_lab` after the successful logon. | High |

## Attack Flow

```text
Password Guessing
T1110.001
      |
      v
Successful Use of a Local Account
T1078.003
      |
      v
Creation of a Local Account
T1136.001
```

## Mapping Notes

- `T1110.001` is used because the lab activity repeatedly targeted a single account. The evidence does not show one password tested across many accounts, so password spraying is not assigned.
- `T1078.003` reflects the successful use of an existing local account. If the account were confirmed as a domain account, `T1078.002` would be more appropriate.
- `T1136.001` reflects the creation of a local Windows account for a potential alternate access path.
- The mapping describes observed behavior only. It does not attribute the activity to a threat actor or campaign.

MITRE ATT&CK technique definitions were verified against the live Enterprise ATT&CK pages on June 15, 2026.

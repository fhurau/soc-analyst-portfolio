# Sigma Detections

Portable Sigma rules for behavior identified in the portfolio investigations.

| Rule | Data Source | ATT&CK Mapping | Status |
| --- | --- | --- | --- |
| [New Local User Account Created](new-local-user-created.yml) | Windows Security Event ID `4720` | Create Account: Local Account (`T1136.001`) | Test |

The rule requires environment-specific validation. Event ID `4720` records account creation; deployments should distinguish expected provisioning and account creation on domain controllers from unexpected local account creation on member systems.

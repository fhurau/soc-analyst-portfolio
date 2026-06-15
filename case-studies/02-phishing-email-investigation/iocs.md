# Indicators of Compromise

## Indicator Register

| Type | Defanged or Lab Value | Context | Confidence |
| --- | --- | --- | --- |
| Email address | `billing@billing-alert.example` | Visible sender | High |
| Email address | `bounce@billing-alert.example` | Envelope sender | High |
| Email address | `support@secure-review.example` | Reply-To address | High |
| Domain | `billing-alert.example` | Sender domain | High |
| Domain | `secure-review.example` | Reply-To and URL domain | High |
| URL | `hxxps://secure-review[.]example/account/verify` | Credential-verification lure | High |
| Subject pattern | `URGENT: Unpaid invoice - account suspension pending` | Social-engineering theme | Medium |
| Message ID | `<LAB-PHISH-001@billing-alert.example>` | Message correlation | High |

## IP Addresses

No source or destination IP address was retained in the sanitized lab artifact. No IP-based indicator is asserted.

## Recipient

`finance.user@corp.example` is an affected lab entity, not a malicious indicator.

## Handling Notes

- All domains use the reserved `.example` namespace.
- The URL is defanged with `hxxps` and `[.]`.
- These values are synthetic and must not be used as real threat intelligence.
- Indicator blocking should be supported by validation and environmental context.
- Behavioral detections should accompany IOC-based controls because infrastructure can change.

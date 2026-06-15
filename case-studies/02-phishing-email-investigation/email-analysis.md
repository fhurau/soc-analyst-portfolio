# Email Analysis

## Artifact Summary

| Field | Lab Value |
| --- | --- |
| Message ID | `<LAB-PHISH-001@billing-alert.example>` |
| Received time | `2026-06-10 02:14:08 UTC` |
| Envelope sender | `bounce@billing-alert.example` |
| Visible sender | `Billing Support <billing@billing-alert.example>` |
| Reply-To | `support@secure-review.example` |
| Recipient | `finance.user@corp.example` |
| Subject | `URGENT: Unpaid invoice - account suspension pending` |
| Attachment | None |

All values are synthetic and use reserved domains.

## Sender Analysis

The visible sender used a generic billing-support identity. The domain `billing-alert.example` did not match the organization referenced in the message body.

Additional concerns:

- The envelope sender and visible sender used the same unfamiliar domain.
- The `Reply-To` address used a second domain, `secure-review.example`.
- The display name attempted to convey authority without identifying a verifiable individual.
- No prior trusted correspondence from the sender was present in the lab mailbox.

### Authentication Results

| Control | Lab Result | Assessment |
| --- | --- | --- |
| SPF | Fail | Sending source was not authorized by the lab domain policy |
| DKIM | None | No valid signature was available |
| DMARC | Fail | Domain alignment and authentication requirements were not met |

Authentication failures support suspicion but are not sufficient alone to classify a message as malicious.

## Recipient Analysis

The recipient worked in a finance-related role, making invoice-themed communication plausible. However:

- The user did not recognize the sender.
- No matching invoice or open billing request was known.
- The message arrived outside an established business thread.
- The user reported the email before clicking the link.

## Subject Analysis

Subject:

```text
URGENT: Unpaid invoice - account suspension pending
```

Suspicious characteristics:

- Uses urgency to reduce careful review
- Threatens service or account suspension
- References a financial issue without a verifiable invoice number
- Encourages immediate action rather than normal business validation

## Body Analysis

The message claimed that an unpaid invoice required immediate account verification. It instructed the recipient to use an embedded button to prevent suspension.

Observed social-engineering techniques:

- Financial pretext
- Fear of business disruption
- Artificial time pressure
- Generic greeting
- Lack of verifiable account or invoice details
- Request to leave the email environment and authenticate externally

## URL Analysis

| Attribute | Observation |
| --- | --- |
| Display text | `Review Invoice and Verify Account` |
| Defanged URL | `hxxps://secure-review[.]example/account/verify` |
| Scheme | HTTPS |
| Domain | `secure-review.example` |
| Path | `/account/verify` |
| Domain relationship | Does not match the sender domain or impersonated organization |
| User click | Not observed |

The URL was suspicious because it used a separate external domain and an account-verification path. HTTPS indicates encrypted transport, not legitimacy.

No live interaction with the lab URL was required for this analysis.

## Attachment Analysis

No attachment was present. The phishing attempt relied on an embedded link.

## Suspicious Indicators

- Unfamiliar sender domain
- Sender and `Reply-To` domain mismatch
- Failed SPF and DMARC evaluation
- Missing valid DKIM signature
- Urgent financial language
- Threat of account suspension
- Generic greeting and limited business context
- URL domain unrelated to the claimed organization
- Account-verification URL path

## Analyst Assessment

The combined sender, authentication, content, and URL indicators support classification as a credential-phishing attempt. No user execution or compromise was observed.

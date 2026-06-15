# Skills Matrix

This matrix links each capability to work published in the repository. It describes demonstrated portfolio activity rather than assigning unsupported proficiency scores.

| Capability | Applied Work | Portfolio Evidence |
| --- | --- | --- |
| Alert triage and investigation | Reviewed alert context, affected entities, evidence, scope, and verdict | [Case Studies](case-studies/) |
| SIEM analysis | Built Splunk searches and used ELK/Kibana-style investigation workflows | [Brute Force Queries](case-studies/01-bruteforce-to-persistence/splunk-queries.md), [Boogeyman 3](case-studies/04-boogeyman-3-incident-report/) |
| Windows Event Log analysis | Investigated Events `4625`, `4624`, and `4720` | [Brute Force to Persistence](case-studies/01-bruteforce-to-persistence/) |
| Sysmon and process analysis | Reconstructed parent-child relationships, command lines, and file activity | [Tempest](case-studies/05-tempest-incident-report/), [PowerShell Data Staging](case-studies/07-powershell-data-exfiltration/) |
| Phishing analysis | Reviewed sender context, authentication results, content, URLs, and attachments | [Phishing Email Investigation](case-studies/06-phishing-email-investigation/), [Boogeyman 1](case-studies/02-boogeyman-1-incident-report/) |
| Network and PCAP analysis | Correlated endpoint execution with DNS and network activity | [Boogeyman 1](case-studies/02-boogeyman-1-incident-report/), [Tempest](case-studies/05-tempest-incident-report/) |
| Memory and process-tree analysis | Used volatile artifacts and process relationships to assess staged execution | [Boogeyman 2](case-studies/03-boogeyman-2-incident-report/) |
| MITRE ATT&CK mapping | Separated confirmed, conditional, and unobserved techniques with rationale | [Case Study ATT&CK Mappings](case-studies/) |
| Detection engineering | Created Sigma and Splunk detections with false-positive and tuning guidance | [Detections](detections/) |
| Incident reporting | Produced executive summaries, timelines, verdicts, and response recommendations | [Case Studies](case-studies/) |
| Security automation | Built a dependency-free Python tool that generates Markdown incident reports | [Alert Report Generator](automation/alert-report-generator/) |
| Backend and identity context | Applied experience with APIs, OAuth2/OIDC, Java, Spring Boot, and system integration | [About Me](ABOUT-ME.md) |

## Development Priorities

- Expand detection coverage beyond account creation
- Add safe validation examples for Sigma and Splunk content
- Continue improving investigation depth across identity, endpoint, email, and network telemetry
- Extend automation only where it improves analyst consistency and reporting quality

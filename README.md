# SOC Analyst Portfolio

I am a Software Engineer from Indonesia transitioning into Security Operations. This portfolio demonstrates practical work in SOC investigation, SIEM and log analysis, detection engineering, incident reporting, and security automation.

My software engineering background includes backend development, APIs, OAuth2/OIDC, Java, Spring Boot, system integration, and application logging. That experience helps me investigate authentication flows, interpret system behavior, work with structured telemetry, and translate findings into clear detections and response actions.

## Portfolio Highlights

- Structured incident reports with evidence summaries, timelines, verdicts, and response recommendations
- Windows Security Event Log, Sysmon, email, memory, and packet-capture analysis
- SIEM investigation using Splunk and ELK/Kibana-style workflows
- Evidence-based MITRE ATT&CK mapping with confirmed and conditional techniques separated
- Sigma and Splunk detection content with deployment and tuning guidance
- Python automation for consistent alert-report generation

## Featured Case Studies

| Case Study | Investigation Focus | Key Deliverables |
| --- | --- | --- |
| [Brute Force to Persistence](case-studies/01-bruteforce-to-persistence/) | Windows authentication failures, successful access, and local account creation | Incident report, Splunk queries, ATT&CK mapping |
| [Boogeyman 1: SOC Incident Report](case-studies/02-boogeyman-1-incident-report/) | Phishing, PowerShell activity, and packet-capture correlation | Spoiler-safe report, evidence review, timeline |
| [Boogeyman 2: SOC Incident Report](case-studies/03-boogeyman-2-incident-report/) | Malicious document behavior, process lineage, and memory artifacts | Spoiler-safe report, impact assessment, ATT&CK mapping |
| [Boogeyman 3: SOC Incident Report](case-studies/04-boogeyman-3-incident-report/) | SIEM analysis, trusted-binary abuse, and multi-stage execution | Spoiler-safe report, evidence correlation, response guidance |
| [Tempest: SOC Incident Report](case-studies/05-tempest-incident-report/) | Sysmon, Windows events, browser artifacts, DNS, and PCAP | Spoiler-safe report, timeline, detection improvements |
| [Phishing Email Investigation](case-studies/06-phishing-email-investigation/) | Email triage, sender analysis, URL review, and IOC handling | Incident report, email analysis, sanitized IOC register |
| [PowerShell Data Staging Investigation](case-studies/07-powershell-data-exfiltration/) | Process ancestry, network-share collection, possible staging, and suspicious DNS activity | Incident report, Splunk queries, process tree |

## Repository Sections

- [Case Studies](case-studies/) - SOC investigations and professional incident reports
- [Detections](detections/) - Sigma and Splunk detection content
- [Security Automation](automation/alert-report-generator/) - Beginner-friendly Python report generator
- [Skills Matrix](SKILLS-MATRIX.md) - Capabilities linked to portfolio evidence
- [About Me](ABOUT-ME.md) - Background, positioning, and target roles

## Target Roles

- Remote SOC Analyst
- MDR Analyst
- Security Operations Analyst
- Junior Detection Engineer

## Portfolio Scope

The Boogeyman and Tempest reports are spoiler-safe SOC incident reports, not walkthroughs. They omit flags, exact room answers, and challenge-solving steps.

All published evidence comes from lab environments or sanitized samples. No confidential production data is included, and conditional findings are not presented as confirmed activity.

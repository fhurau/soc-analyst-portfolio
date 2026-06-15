"""Generate a professional Markdown incident report from analyst input."""

import re
from datetime import datetime
from pathlib import Path


VALID_SEVERITIES = {
    "low": "Low",
    "medium": "Medium",
    "high": "High",
    "critical": "Critical",
}


def ask_required(prompt: str) -> str:
    """Ask for a value until the analyst enters non-empty text."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field is required. Please enter a value.")


def ask_severity() -> str:
    """Ask for and validate the alert severity."""
    while True:
        value = input("Severity (Low/Medium/High/Critical): ").strip().lower()
        if value in VALID_SEVERITIES:
            return VALID_SEVERITIES[value]
        print("Invalid severity. Enter Low, Medium, High, or Critical.")


def create_safe_slug(title: str) -> str:
    """Convert the alert title into a safe lowercase filename component."""
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return slug or "incident-report"


def build_report(
    alert_title: str,
    severity: str,
    affected_host: str,
    affected_user: str,
    evidence_summary: str,
    analyst_verdict: str,
    recommended_response: str,
    generated_at: datetime,
) -> str:
    """Build the Markdown report content."""
    generated_time = generated_at.astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")

    return f"""# Incident Report: {alert_title}

## Incident Details

| Field | Value |
| --- | --- |
| Alert title | {alert_title} |
| Severity | {severity} |
| Report generated | {generated_time} |
| Status | Under review |

## Executive Summary

A security alert titled **{alert_title}** was reviewed and assigned a severity of **{severity}**. This report records the affected entities, available evidence, analyst assessment, and recommended response.

## Affected Entities

| Entity | Value |
| --- | --- |
| Host | {affected_host} |
| User | {affected_user} |

## Evidence Summary

{evidence_summary}

## Analyst Verdict

{analyst_verdict}

## Recommended Response

{recommended_response}

## Documentation Note

This report was generated from analyst-provided input. Findings should be validated against the available security telemetry before final incident closure.
"""


def main() -> None:
    """Collect alert details and write the generated report to disk."""
    print("SOC Alert Report Generator")
    print("--------------------------")

    alert_title = ask_required("Alert title: ")
    severity = ask_severity()
    affected_host = ask_required("Affected host: ")
    affected_user = ask_required("Affected user: ")
    evidence_summary = ask_required("Evidence summary: ")
    analyst_verdict = ask_required("Analyst verdict: ")
    recommended_response = ask_required("Recommended response: ")

    generated_at = datetime.now().astimezone()
    timestamp = generated_at.strftime("%Y%m%d-%H%M%S")
    filename = f"{create_safe_slug(alert_title)}-{timestamp}.md"
    output_path = Path.cwd() / filename

    report = build_report(
        alert_title=alert_title,
        severity=severity,
        affected_host=affected_host,
        affected_user=affected_user,
        evidence_summary=evidence_summary,
        analyst_verdict=analyst_verdict,
        recommended_response=recommended_response,
        generated_at=generated_at,
    )

    try:
        output_path.write_text(report, encoding="utf-8")
    except OSError as error:
        print(f"Unable to create the report: {error}")
        return

    print(f"\nReport created: {output_path.name}")


if __name__ == "__main__":
    main()

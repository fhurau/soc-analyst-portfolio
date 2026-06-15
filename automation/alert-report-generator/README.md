# Alert Report Generator

## Project Purpose

Alert Report Generator is a small Python tool that converts analyst input into a structured Markdown incident report. It provides a consistent starting point for documenting security alerts without requiring external libraries.

## SOC Use Case

The tool prompts the analyst for:

- Alert title
- Severity
- Affected host
- Affected user
- Evidence summary
- Analyst verdict
- Recommended response

It then creates a timestamped report containing incident details, an executive summary, affected entities, evidence, the analyst verdict, and response recommendations.

## How to Run

Python 3 is required. From this project directory, run:

```bash
python report_generator.py
```

On Windows, the Python launcher can also be used:

```powershell
py report_generator.py
```

Enter a value at each prompt. Severity accepts only `Low`, `Medium`, `High`, or `Critical`; capitalization is normalized automatically.

The generated Markdown file is saved in the current directory. Run the script from `automation/alert-report-generator/` if reports should be created beside the project files.

## Example Usage

```text
SOC Alert Report Generator
--------------------------
Alert title: Suspicious PowerShell Execution
Severity (Low/Medium/High/Critical): High
Affected host: LAB-WS01
Affected user: lab.user
Evidence summary: PowerShell launched an unusual child process.
Analyst verdict: True positive requiring investigation.
Recommended response: Isolate the host and review related process activity.

Report created: suspicious-powershell-execution-20260615-143025.md
```

## Example Output Filename

```text
suspicious-powershell-execution-20260615-143025.md
```

The title is converted to a safe lowercase filename. If a report with the same timestamp already exists, the script adds a numeric suffix instead of overwriting it.

## Output Handling

The report contains the values entered by the analyst. Use sanitized or authorized data, review the generated content before sharing it, and do not enter credentials, tokens, or other secrets.

## Project Note

This is a beginner-friendly SOC automation project. The code intentionally uses only the Python standard library and keeps the workflow simple enough to extend with additional report fields later.

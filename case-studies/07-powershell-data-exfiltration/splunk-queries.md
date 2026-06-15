# Splunk Investigation Queries

## Assumptions

The examples use Sysmon process creation events in `index=windows` with `sourcetype=XmlWinEventLog:Microsoft-Windows-Sysmon/Operational` and `EventCode=1`.

Field names vary by Splunk add-on and ingestion pipeline. Adapt `Image`, `ParentImage`, `CommandLine`, `ParentProcessId`, `ProcessId`, `User`, and `host` to the local data model.

All values are synthetic lab indicators.

## PowerShell Process Execution

Review PowerShell activity on the affected workstation.

```spl
index=windows sourcetype="XmlWinEventLog:Microsoft-Windows-Sysmon/Operational"
EventCode=1 host="LAB-WS02"
Image="*\\powershell.exe"
| table _time host User ParentImage Image CommandLine ParentProcessId ProcessId
| sort 0 _time
```

Hunt for PowerShell spawning the utilities used in this sequence.

```spl
index=windows sourcetype="XmlWinEventLog:Microsoft-Windows-Sysmon/Operational"
EventCode=1 ParentImage="*\\powershell.exe"
(Image="*\\net.exe" OR Image="*\\robocopy.exe" OR Image="*\\nslookup.exe")
| table _time host User ParentImage Image CommandLine ParentProcessId ProcessId
| sort 0 _time
```

## Network Share Mapping with net.exe

Identify mapped-drive commands.

```spl
index=windows sourcetype="XmlWinEventLog:Microsoft-Windows-Sysmon/Operational"
EventCode=1 Image="*\\net.exe"
CommandLine="* use *"
| rex field=CommandLine "(?i)use\\s+(?<drive_letter>[A-Z]:)\\s+(?<share_path>\\\\\\\\[^\\s]+)"
| table _time host User ParentImage CommandLine drive_letter share_path
| sort 0 _time
```

Investigate the lab mapping:

```spl
index=windows sourcetype="XmlWinEventLog:Microsoft-Windows-Sysmon/Operational"
EventCode=1 host="LAB-WS02"
Image="*\\net.exe"
CommandLine="*Z:*"
CommandLine="*\\\\LAB-FS01\\FinanceArchive*"
| table _time host User ParentImage Image CommandLine
```

## robocopy.exe File Copy Activity

Review Robocopy process execution and paths.

```spl
index=windows sourcetype="XmlWinEventLog:Microsoft-Windows-Sysmon/Operational"
EventCode=1 Image="*\\robocopy.exe"
| table _time host User ParentImage CommandLine ParentProcessId ProcessId
| sort 0 _time
```

Hunt for copies from mapped drives into temporary or uncommon local directories.

```spl
index=windows sourcetype="XmlWinEventLog:Microsoft-Windows-Sysmon/Operational"
EventCode=1 Image="*\\robocopy.exe"
| where match(CommandLine, "(?i)\\b[A-Z]:\\\\")
    AND match(CommandLine, "(?i)(ProgramData|Temp|Users\\\\Public)")
| table _time host User ParentImage CommandLine
| sort 0 _time
```

## nslookup.exe Suspicious DNS Activity

Review `nslookup.exe` execution.

```spl
index=windows sourcetype="XmlWinEventLog:Microsoft-Windows-Sysmon/Operational"
EventCode=1 Image="*\\nslookup.exe"
| table _time host User ParentImage CommandLine ParentProcessId ProcessId
| sort 0 _time
```

Investigate the synthetic domain:

```spl
index=windows sourcetype="XmlWinEventLog:Microsoft-Windows-Sysmon/Operational"
EventCode=1 host="LAB-WS02"
Image="*\\nslookup.exe"
CommandLine="*sync-gateway.example*"
| table _time host User ParentImage Image CommandLine
```

If Sysmon DNS query events are collected:

```spl
index=windows sourcetype="XmlWinEventLog:Microsoft-Windows-Sysmon/Operational"
EventCode=22 host="LAB-WS02"
QueryName="sync-gateway.example"
| table _time host Image ProcessId QueryName QueryStatus QueryResults
| sort 0 _time
```

## Parent-Child Process Relationship

Display direct PowerShell descendants.

```spl
index=windows sourcetype="XmlWinEventLog:Microsoft-Windows-Sysmon/Operational"
EventCode=1 host="LAB-WS02"
ParentImage="*\\powershell.exe"
(Image="*\\net.exe" OR Image="*\\robocopy.exe" OR Image="*\\nslookup.exe")
| eval child_process=replace(Image, "^.*\\\\", "")
| table _time User ParentImage child_process CommandLine ParentProcessId ProcessId
| sort 0 _time
```

Group the child processes by parent process identifier.

```spl
index=windows sourcetype="XmlWinEventLog:Microsoft-Windows-Sysmon/Operational"
EventCode=1 host="LAB-WS02"
(Image="*\\powershell.exe" OR ParentImage="*\\powershell.exe")
| stats earliest(_time) AS first_seen
    latest(_time) AS last_seen
    values(Image) AS processes
    values(CommandLine) AS commands
    BY host User ParentProcessId
| convert ctime(first_seen) ctime(last_seen)
```

## Timeline Reconstruction

Reconstruct the complete synthetic sequence.

```spl
index=windows sourcetype="XmlWinEventLog:Microsoft-Windows-Sysmon/Operational"
host="LAB-WS02"
(
    (EventCode=1 Image="*\\powershell.exe")
    OR (EventCode=1 Image="*\\net.exe" CommandLine="*Z:*")
    OR (EventCode=1 Image="*\\robocopy.exe")
    OR (EventCode=1 Image="*\\nslookup.exe")
    OR (EventCode=22 QueryName="sync-gateway.example")
)
| eval activity=case(
    EventCode=22, "DNS query",
    match(Image, "(?i)\\\\powershell\\.exe$"), "PowerShell execution",
    match(Image, "(?i)\\\\net\\.exe$"), "Network share mapping",
    match(Image, "(?i)\\\\robocopy\\.exe$"), "File copy",
    match(Image, "(?i)\\\\nslookup\\.exe$"), "DNS lookup process"
)
| table _time activity host User ParentImage Image CommandLine ProcessId ParentProcessId QueryName
| sort 0 _time
```

## Tuning Considerations

- Baseline approved backup, deployment, and administrative use of `net.exe` and `robocopy.exe`.
- Retain full command lines and process ancestry.
- Increase severity when the copy destination is a temporary or hidden directory.
- Correlate file-copy volume with proxy, firewall, DNS, and network-flow telemetry.
- Do not classify DNS C2 or exfiltration from a single `nslookup.exe` event.

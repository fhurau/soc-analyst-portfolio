# Process Tree

## Reconstructed Lineage

```text
powershell.exe
|-- net.exe use Z: \\LAB-FS01\FinanceArchive /persistent:no
|-- robocopy.exe Z:\Quarterly C:\ProgramData\Cache\Quarterly *.xlsx *.pdf /E /R:1 /W:1
\-- nslookup.exe sync-gateway.example
```

All values are synthetic lab data.

## Process Relationship

| Parent | Child | Purpose Observed | Analyst Assessment |
| --- | --- | --- | --- |
| `powershell.exe` | `net.exe` | Mapped a remote share to `Z:` | Suspicious network-share access |
| `powershell.exe` | `robocopy.exe` | Copied selected documents to a local directory | Possible data staging |
| `powershell.exe` | `nslookup.exe` | Resolved a suspicious domain | Suspicious DNS activity |

## Command-Line Review

### PowerShell

PowerShell served as the common execution context. The process was not associated with an approved administrative task in the lab.

### net.exe

```text
net.exe use Z: \\LAB-FS01\FinanceArchive /persistent:no
```

The command created temporary access to a network share. Mapping a drive is legitimate in many environments, but the parent process and subsequent copy activity increased its relevance.

### robocopy.exe

```text
robocopy.exe Z:\Quarterly C:\ProgramData\Cache\Quarterly *.xlsx *.pdf /E /R:1 /W:1
```

The command selected spreadsheet and PDF files from the mapped share and copied them into an unusual local directory. This is consistent with possible collection and staging behavior.

### nslookup.exe

```text
nslookup.exe sync-gateway.example
```

The command queried a suspicious domain after the copy operation. It may reflect connectivity testing or suspicious network reconnaissance. A single lookup does not establish DNS C2 or exfiltration.

## Analytical Limitations

- Process creation confirms execution, not operator intent.
- File-copy commands do not prove that every matched file was copied successfully without supporting file telemetry.
- A local staging pattern does not prove later transfer.
- DNS resolution does not prove data exchange.

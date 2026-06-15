# Splunk Queries

## Assumptions

The examples use `index=windows` and `sourcetype=WinEventLog:Security`. Field names vary by Splunk add-on and ingestion method, so adapt `TargetUserName`, `IpAddress`, `Logon_Type`, `SubjectUserName`, and `host` to the local data model.

The values below are synthetic lab indicators.

## Event ID 4625: Failed Logons

Identify repeated failures by account, source, host, and logon type.

```spl
index=windows sourcetype=WinEventLog:Security EventCode=4625
| stats count AS failed_logons min(_time) AS first_seen max(_time) AS last_seen
    values(Logon_Type) AS logon_types
    BY host TargetUserName IpAddress
| where failed_logons >= 5
| convert ctime(first_seen) ctime(last_seen)
| sort - failed_logons
```

Investigate the targeted lab account:

```spl
index=windows sourcetype=WinEventLog:Security EventCode=4625
TargetUserName="lab.user"
| table _time host TargetUserName IpAddress Logon_Type Failure_Reason Status Sub_Status
| sort 0 _time
```

## Event ID 4624: Successful Logons

Review successful remote interactive logons for the targeted account.

```spl
index=windows sourcetype=WinEventLog:Security EventCode=4624
TargetUserName="lab.user" Logon_Type=10
| table _time host TargetUserName IpAddress Logon_Type AuthenticationPackageName
| sort 0 _time
```

## Event ID 4720: Local User Creation

Identify new user accounts and the accounts responsible for creating them.

```spl
index=windows sourcetype=WinEventLog:Security EventCode=4720
| table _time host SubjectUserName SubjectDomainName TargetUserName TargetDomainName
| sort 0 - _time
```

Investigate the lab account created during this scenario:

```spl
index=windows sourcetype=WinEventLog:Security EventCode=4720
TargetUserName="svc_backup_lab"
| table _time host SubjectUserName SubjectDomainName TargetUserName TargetDomainName
```

## Correlation: Failures Followed by Success

This search summarizes failed and successful authentication activity in five-minute windows. It is a hunting query and requires tuning before production use.

```spl
index=windows sourcetype=WinEventLog:Security (EventCode=4625 OR EventCode=4624)
| eval outcome=if(EventCode=4625, "failure", "success")
| bin _time span=5m
| stats count(eval(outcome="failure")) AS failures
    count(eval(outcome="success")) AS successes
    values(EventCode) AS event_ids
    BY _time host TargetUserName IpAddress
| where failures >= 5 AND successes >= 1
| sort 0 _time
```

## Correlation: Authentication and Account Creation

Review the complete event sequence for the affected host and accounts.

```spl
index=windows sourcetype=WinEventLog:Security
host="LAB-WS01"
(
    (EventCode=4625 TargetUserName="lab.user")
    OR (EventCode=4624 TargetUserName="lab.user")
    OR (EventCode=4720 TargetUserName="svc_backup_lab")
)
| eval activity=case(
    EventCode=4625, "Failed logon",
    EventCode=4624, "Successful logon",
    EventCode=4720, "Local account created"
)
| table _time EventCode activity host SubjectUserName TargetUserName IpAddress Logon_Type
| sort 0 _time
```

## Tuning Considerations

- Exclude approved vulnerability scanners, jump hosts, and identity testing systems.
- Apply different thresholds to service accounts and user accounts.
- Retain source address, workstation name, logon type, and failure reason fields.
- Treat a success after repeated failures as higher confidence when the account, source, and destination match.
- Raise priority when account creation or privileged group membership changes follow the successful logon.

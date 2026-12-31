# Attack 7: Cron persistence

| | |
|---|---|
| Data | SIMULATED, run by me in my own isolated lab |
| Log time | 2026-10-31, 15:34:43 to 15:38:24 |
| Session | `d073975be95f` |

Cowrie log times in this lab read 5 hours ahead of real UTC, although they end in `Z`.

## What I did

I logged in, listed the cron jobs and then tried to add one that runs every minute. The path `/tmp/x` is fake.

```bash
ssh <lab-account>@<vm-ip> -p 2222
crontab -l
echo "* * * * * /tmp/x" | crontab -
exit
```

## What the log showed

Login at 15:36:04, `crontab -l` at 15:36:24, the `echo` line at 15:36:59 and `exit` at 15:38:21. The session has 13 events and lasted 145163 ms. There is no file event and no failed command event.

## MITRE ATT&CK mapping

**[T1053.003 Scheduled Task/Job: Cron](https://attack.mitre.org/techniques/T1053/003/)**, used for **Persistence** (ATT&CK also lists Execution and Privilege Escalation).

Cron runs commands on a schedule. An attacker adds a job so their program starts again on its own. `* * * * *` means every minute. `crontab -l` only lists jobs; the line piped into `crontab -` is the part that tries to install one.

## How a defender would spot it

**What to watch**

Text being piped into `crontab -`, especially a job that runs something from `/tmp` every minute.

**How to check it**

Pull every event of the session and read them in order:

```bash
grep d073975be95f cowrie.json*
```

On a real server, check `crontab -l` for each user, the `/etc/cron*` folders and the cron logs.

**What could be a false alarm**

Installers, backups and admins create cron jobs.

**What to do**

- Read the job and inspect the file it runs.
- Remove it if nobody approved it.
- Look for how the attacker got in.

**How to make it harder**

Control who may use cron with `cron.allow`.

## Limits of this test

- The log shows the command. It does not show that a job was stored or ran.

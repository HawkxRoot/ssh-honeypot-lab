# Attack 4: Recon after login

| | |
|---|---|
| Data | SIMULATED, run by me in my own isolated lab |
| Log time | 2026-10-31, 04:13:44 to 04:17:11 |
| Session | `cc4e34486973` |

Cowrie log times in this lab read 5 hours ahead of real UTC, although they end in `Z`.

## What I did

I logged in with the lab account and looked around the system the way an intruder would.

```bash
ssh <lab-account>@<vm-ip> -p 2222
uname -a
cat /proc/cpuinfo
whoami
free -m
ps aux
ls
ls
exit
```

## What the log showed

One successful login, then 8 `cowrie.command.input` events in the order above. The session lasted about 2 minutes 11 seconds. Cowrie answered with made-up system details and both `ls` commands returned nothing.

## MITRE ATT&CK mapping

Tactic **Discovery**: learning about a system after getting in.

**[T1082 System Information Discovery](https://attack.mitre.org/techniques/T1082/)** covers `uname -a`, `cat /proc/cpuinfo` and `free -m`, which reveal the kernel, CPU and memory.

**[T1083 File and Directory Discovery](https://attack.mitre.org/techniques/T1083/)** covers `ls`, which lists files.

`whoami` and `ps aux` have their own entries (account and process discovery). I did not map them in this exercise.

## How a defender would spot it

**What to watch**

Several system information commands close together in a new session, especially from an unfamiliar IP.

**How to check it**

Pull every event of the session and read them in order:

```bash
grep cc4e34486973 cowrie.json*
```

Read the `commands` column in the sessions CSV. Three or more of these commands in one session is a reasonable thing to review.

**What could be a false alarm**

Admins and monitoring scripts run the same commands every day.

**What to do**

- Check who logged in and from where.
- Read the rest of the session for downloads or persistence.
- If the login is not expected, end it and reset the account.

**How to make it harder**

Give accounts only the access they need and limit who can reach SSH.

## Limits of this test

- The system is fake, so this shows what was typed and nothing about real system behaviour.

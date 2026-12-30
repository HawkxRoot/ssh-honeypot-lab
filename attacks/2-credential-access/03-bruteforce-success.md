# Attack 3: Brute force that succeeds

| | |
|---|---|
| Data | SIMULATED, run by me in my own isolated lab |
| Log time | 2026-10-31, 03:37 |
| Session | `9ecf35dfcc82` |

Cowrie log times in this lab read 5 hours ahead of real UTC, although they end in `Z`.

## What I did

I logged in by hand, entered two wrong passwords and then the correct one. I typed it manually to keep the lab password out of my wordlists.

```bash
ssh <lab-account>@<vm-ip> -p 2222
```

## What the log showed

Two `cowrie.login.failed` events at 03:37:10 and 03:37:18, then `cowrie.login.success` at 03:37:37. I typed `exit` and the session closed at 03:37:59, about 51 seconds long.

## MITRE ATT&CK mapping

**[T1110 Brute Force](https://attack.mitre.org/techniques/T1110/)**, tactic **Credential Access**, covers the wrong attempts before the success.

**[T1078.003 Valid Accounts: Local Accounts](https://attack.mitre.org/techniques/T1078/003/)**, used here for **Initial Access**, covers what happens next. Once the password is right, the attacker is using a real account on that one machine. The login itself looks normal, so the failures just before it are what give it away.

## How a defender would spot it

**What to watch**

A successful login that comes straight after failures from the same source IP.

**How to check it**

Pull every event of the session and read them in order:

```bash
grep 9ecf35dfcc82 cowrie.json*
```

In the sessions CSV, look for rows where `fail_count` and `success_count` are both above 0. Also check earlier sessions from the same IP, because an attacker's failures and success can be in different sessions.

**What could be a false alarm**

A real user who mistypes a password twice produces exactly this pattern. The source IP, time of day and later commands help tell them apart.

**What to do**

- Confirm with the account owner.
- If it was not them, end the session and reset the password.
- Review every command run after the login.

**How to make it harder**

Use SSH keys with multi-factor authentication.

## Limits of this test

- I already knew the password, so this shows the log pattern and not a real guessing attack.
- Three attempts is far fewer than a real brute force.

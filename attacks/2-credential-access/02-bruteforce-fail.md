# Attack 2: Brute force that fails

|          |                                             |
| -------- | ------------------------------------------- |
| Data     | SIMULATED, run by me in my own isolated lab |
| Log time | 2026-10-31, 02:51:37 to 03:03:24            |
| Session  | 161 sessions, identified by the time window |

Cowrie log times in this lab read 5 hours ahead of real UTC, although they end in `Z`.

## What I did

I ran `hydra` from Kali against the honeypot with 20 usernames and 100 passwords, which is 2000 planned attempts, 4 at a time. I left both accepted accounts out of the lists so that no attempt could succeed.

```bash
hydra -L users.txt -P pass.txt -s 2222 -t 4 ssh://<vm-ip>
```

## What the log showed

161 sessions, 2080 `cowrie.login.failed` events and no successful login, in about 11 minutes. That is about 13 attempts per session. Cowrie logged 80 more attempts than hydra planned.

## MITRE ATT&CK mapping

**[T1110 Brute Force](https://attack.mitre.org/techniques/T1110/)**, tactic **Credential Access**.

The goal of this tactic is to obtain a working username and password. Brute force does that by trying many until one works. This run matches the sub-technique T1110.001 Password Guessing, because the passwords came from a list and were tried against a live service. It maps even though it failed, since ATT&CK describes what was attempted.

## How a defender would spot it

**What to watch**

Many failed logins from one source IP in a short time, across several usernames. Here the rate was close to 3 per second, far faster than a person types.

**How to check it**

Run my `sessionize.py`, then look at `fail_count` and `src_ip` in the sessions CSV. Add the failures per IP and compare them with the time window. A starting alert could be 10 failures from one IP in 5 minutes. I have not tested that number.

**What could be a false alarm**

A script or service still using an old password can fail repeatedly. It usually sticks to one username.

**What to do**

- Block or rate limit the source IP.
- Search for any successful login from the same IP.
- Check that the targeted usernames have strong passwords.

**How to make it harder**

Use SSH keys, turn off password login and add rate limiting such as `fail2ban`.

## Limits of this test

- The attack came from one IP with a small list. A spread-out attack from many IPs would pass a per-IP threshold.
- An earlier total of 2080 included 80 attempts from testing before this run.

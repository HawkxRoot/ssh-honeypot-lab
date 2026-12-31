# Attack 11: Different SSH clients

| | |
|---|---|
| Data | SIMULATED, run by me in my own isolated lab |
| Log time | 2026-10-31, 17:00:31 to 17:02:21 |
| Session | `195a537d4452` and `877fcbbbc5fe` |

Cowrie log times in this lab read 5 hours ahead of real UTC, although they end in `Z`.

## What I did

I ran `whoami` with the normal `ssh` client and then with a small `paramiko` script, using the same account.

```bash
ssh <lab-account>@<vm-ip> -p 2222 'whoami'
python3 paramiko_test.py
```

## What the log showed

| | OpenSSH | paramiko |
|---|---|---|
| Session | `195a537d4452` | `877fcbbbc5fe` |
| Client version | `SSH-2.0-OpenSSH_10.2p1 Debian-3` | `SSH-2.0-paramiko_4.0.0` |
| HASSH | `eeca2460550b9ded084ecf2f70a75356` | `a2de0f306611e0957be704f5b0e35a82` |
| Events | 10 | 8 |
| Duration | 6431 ms | 344 ms |

Both logged the `whoami` command. The script then failed on my side with `Channel closed` and never received the answer.

## MITRE ATT&CK mapping

**No ATT&CK ID.** A client fingerprint identifies a tool. It is not an action.

## How a defender would spot it

**What to watch**

`HASSH` is a fingerprint built from the algorithms a client offers while the SSH connection is being set up. It appears in `cowrie.client.kex` before any login. A library client where you expect only normal `ssh` is worth a look.

**How to check it**

Compare the `version` and `hassh` columns in the sessions CSV. Search for other sessions with the same `hassh`.

**What could be a false alarm**

Many people and tools share one `HASSH`. Admins use `paramiko` for legitimate automation.

**What to do**

- Group sessions by `HASSH` to link activity from different IPs.
- Treat it as a lead and confirm it with commands and timing.

**How to make it harder**

A fingerprint can be changed by the client, so do not block on it alone.

## Limits of this test

- Only two clients were compared.
- The cause of the `Channel closed` error was not investigated.

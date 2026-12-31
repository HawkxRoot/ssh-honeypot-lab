# Attack 9: Slow human session

| | |
|---|---|
| Data | SIMULATED, run by me in my own isolated lab |
| Log time | 2026-10-31, 16:23:45 to 16:27:20 |
| Session | `62248f39d2c8` |

Cowrie log times in this lab read 5 hours ahead of real UTC, although they end in `Z`.

## What I did

I typed a few commands by hand and paused between them on purpose.

```bash
ssh <lab-account>@<vm-ip> -p 2222
whoami
pwd
ls
exit
```

## What the log showed

Login at 16:24:13, `whoami` at 16:25:03, `pwd` at 16:25:33, `ls` at 16:26:13 and `exit` at 16:27:19. The gaps after login were about 50, 30, 40 and 66 seconds. The session has 14 events and lasted 192302 ms.

## MITRE ATT&CK mapping

**No ATT&CK ID.** ATT&CK lists what an attacker does. Typing speed is how they do it, so this is a behaviour study.

## How a defender would spot it

**What to watch**

Long and uneven gaps between commands suggest someone working by hand.

**How to check it**

In the sessions CSV, check `avg_gap_sec`. My script measures from the first command to the last, so `exit` is included. From the times above it comes to about 45 seconds.

**What could be a false alarm**

A script with built-in delays can copy this. A slow network can also stretch the gaps.

**What to do**

- Treat a hands-on session as higher priority, because someone may be making decisions live.
- Judge it by the commands, not by timing alone.

**How to make it harder**

Timing cannot be prevented. It only helps to sort what to review first.

## Limits of this test

- One session by one person is not a baseline for human behaviour.

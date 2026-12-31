# Attack 10: Fast bot session

| | |
|---|---|
| Data | SIMULATED, run by me in my own isolated lab |
| Log time | 2026-10-31, 16:44:11 to 16:44:19 |
| Session | `8eb88da2840c` |

Cowrie log times in this lab read 5 hours ahead of real UTC, although they end in `Z`.

## What I did

I sent the same three commands as attack 9 inside the `ssh` line, so no interactive shell was used. I still typed the password by hand.

```bash
ssh <lab-account>@<vm-ip> -p 2222 'whoami; pwd; ls'
```

## What the log showed

Login at 16:44:19. One `cowrie.command.input` event holding `whoami; pwd; ls`, about 0.23 seconds after login. The session has 10 events and lasted 8476 ms, mostly password typing. It is about 23 times shorter than attack 9.

## MITRE ATT&CK mapping

**No ATT&CK ID.** Speed is a behaviour and not a technique.

## How a defender would spot it

**What to watch**

Commands that arrive a fraction of a second after login, joined in one line, followed by an immediate disconnect.

**How to check it**

In the sessions CSV this row has `command_count` 1, so `avg_gap_sec` is blank. Do not rely on that column here. Use the command text, `first_time`, `last_time` and `duration_ms`.

**What could be a false alarm**

Backup, monitoring and automation jobs behave exactly like this.

**What to do**

- Check whether the source IP and account belong to a known job.
- If not, treat it as automated access and review the commands.

**How to make it harder**

Restrict automation accounts to known source IPs and specific commands.

## Limits of this test

- I ran this by hand, so it shows the log shape of a scripted session and not a real bot.

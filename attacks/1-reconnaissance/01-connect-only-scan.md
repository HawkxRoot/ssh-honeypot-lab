# Attack 1: Connect-only scan

| | |
|---|---|
| Data | SIMULATED, run by me in my own isolated lab |
| Log time | 2026-10-31, 00:31:18 |
| Session | `de4f6c6abbeb` |

Cowrie log times in this lab read 5 hours ahead of real UTC, although they end in `Z`.

## What I did

From my Kali VM, a connection reached port 2222 on the honeypot and closed at once, with no login. This happened while I was testing the link between the two VMs.

The exact command was not recorded.

## What the log showed

The session has only 2 events: `cowrie.session.connect` and `cowrie.session.closed`. The close came about 4 milliseconds after the connect. There is no client version, login or command.

## MITRE ATT&CK mapping

**[T1595 Active Scanning](https://attack.mitre.org/techniques/T1595/)**, tactic **Reconnaissance**.

Reconnaissance is the stage where an attacker gathers information before getting in. Active scanning means sending traffic to the target to learn about it. A connection that only tests whether a port answers tells the sender that a service is there. The evidence here is weak on its own: it is one connection to one port.

## How a defender would spot it

**What to watch**

A connection that closes almost instantly and never sends an SSH client version. A real SSH client normally announces its version straight after connecting.

**How to check it**

Pull every event of the session and read them in order:

```bash
grep de4f6c6abbeb cowrie.json*
```

Then look for the same source IP touching other ports or hosts. That needs firewall or network logs, which this lab does not collect.

**What could be a false alarm**

Uptime monitors, load balancer health checks and admins testing a port all look the same.

**What to do**

- Note the source IP and check whether it is a known monitoring system.
- If it is unknown, watch it for login attempts that follow.
- Block it if it keeps probing.

**How to make it harder**

Expose SSH only to the networks that need it, using firewall rules.

## Limits of this test

- I cannot state which tool made this connection.
- One connection does not show a scan across many ports or hosts.

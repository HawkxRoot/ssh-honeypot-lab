# Lab setup

Follow these steps to build the same lab. All attack data in this project is SIMULATED.

## What you need

| Machine | Role |
|---|---|
| Windows host with VMware Workstation | Runs both VMs and `sessionize.py` |
| Debian 12 VM, command line only | Runs the Cowrie honeypot |
| Kali VM | Attacker |

I used Cowrie 3.1.4 on Python 3.11.

## 1. Install packages on Debian

Do steps 1 to 3 while the VM has internet access.

```bash
sudo apt-get update
sudo apt-get install -y python3 python3-pip python3-venv python3-minimal libpython3-dev libssl-dev libffi-dev build-essential authbind
```

## 2. Make a user for Cowrie

Cowrie must not run as root.

```bash
sudo adduser --disabled-password cowrie
sudo su - cowrie
```

## 3. Install Cowrie

Run these as the `cowrie` user.

```bash
mkdir ~/my-honeypot
cd ~/my-honeypot
python3 -m venv cowrie-env
source cowrie-env/bin/activate
python -m pip install --upgrade pip
python -m pip install cowrie==3.1.4
cowrie init
```

## 4. Set who can log in

Create `etc/userdb.txt` with one account per line. The format is `username:x:password`. This is an example, so pick your own.

```
labuser:x:ChangeMe123
```

I set two accounts. Mine are not published. Never use a real password here because Cowrie logs every password it sees.

My settings are in [`cowrie.cfg.sanitized`](cowrie.cfg.sanitized). It is a copy of `etc/cowrie.cfg` with the home user name replaced and the `api_key` lines and `[openai]` section removed.

## 5. Cut off the internet

Shut down the VM and set its network adapter to **Host-only** in VMware. Put the Kali VM on the same network.

## 6. Start and stop

```bash
sudo su - cowrie
cd ~/my-honeypot
source cowrie-env/bin/activate
cowrie start
cowrie status
cowrie stop
```

## 7. Attack from Kali

My Kali VM also has a bridged adapter. I disconnect it before running attacks.

```bash
ssh -p 2222 <lab-account>@<vm-ip>
```

Each attack and its commands are in [`attacks/`](../attacks/).

## 8. Read the logs

Cowrie writes to `~/my-honeypot/var/log/cowrie/`. I copy the `cowrie.json` files to Windows with `scp` and run:

```bash
python tools/sessionize.py <log file or folder> <out.csv>
```

It writes one CSV per session and a second one per IP.

Cowrie log times in my lab read 5 hours ahead of real UTC, although they end in `Z`.

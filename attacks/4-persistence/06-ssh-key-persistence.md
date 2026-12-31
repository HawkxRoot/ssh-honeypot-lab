# Attack 6: SSH key persistence

| | |
|---|---|
| Data | SIMULATED, run by me in my own isolated lab |
| Log time | 2026-10-31, 15:17:21 to 15:20:41 |
| Session | `fc0d9c9bb7e8` |

Cowrie log times in this lab read 5 hours ahead of real UTC, although they end in `Z`.

## What I did

I logged in and added a fake key to `authorized_keys`.

```bash
ssh <lab-account>@<vm-ip> -p 2222
mkdir -p ~/.ssh
echo "ssh-rsa FAKEKEY lab" >> ~/.ssh/authorized_keys
exit
```

## What the log showed

Login at 15:18:03, `mkdir` at 15:18:28 and `echo` at 15:18:49. Cowrie also logged a `cowrie.session.file_download` event with `authorized_keys` as the destination and no URL. Nothing was downloaded: Cowrie saves what a redirect writes. The session lasted 162498 ms.

## MITRE ATT&CK mapping

**[T1098.004 Account Manipulation: SSH Authorized Keys](https://attack.mitre.org/techniques/T1098/004/)**, used for **Persistence**.

Persistence means keeping access after the first entry. A key in `authorized_keys` lets the holder of the matching private key log in without the password. Changing the password does not remove it.

## How a defender would spot it

**What to watch**

Any command or file event that writes to `authorized_keys`.

**How to check it**

Pull every event of the session and read them in order:

```bash
grep fc0d9c9bb7e8 cowrie.json*
```

Search all logs for the word `authorized_keys`. On a real server, use file integrity monitoring on that file.

**What could be a false alarm**

Admins and deployment tools add real keys. Approved changes should match a ticket or a known job.

**What to do**

- Compare every key with the approved list and remove unknown ones.
- Reset the password as well.
- Check for logins that already used the key.

**How to make it harder**

Limit who can write the file and manage keys from one central place.

## Limits of this test

- The key is fake and no key login was tested.

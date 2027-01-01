# makes one row per session from a cowrie log. lab data is SIMULATED
# usage: python tools/sessionize.py <file or folder> <out.csv>
import sys                      # to read what we typed after the script name
import os                       # to work with folders
import json                     # to read the log lines
import csv                      # to write the result tables
from datetime import datetime   # to do maths with times

# we need 2 things after the script name: the log and the output file
if len(sys.argv) < 3:
    print("usage: python tools/sessionize.py <file or folder> <out.csv>")
    sys.exit()

log_path = sys.argv[1]
out_path = sys.argv[2]


# ---------- step 1: make a list of log files ----------
log_files = []

if os.path.isdir(log_path):
    # it is a folder, so take every file that starts with cowrie.json
    for file_name in sorted(os.listdir(log_path)):
        if file_name.startswith("cowrie.json"):
            log_files.append(log_path + "/" + file_name)
else:
    # it is one file
    log_files.append(log_path)


# ---------- step 2: read the lines and collect info for each session ----------
sessions = {}       # key = session id, value = info about that session
good_count = 0      # lines we could read
bad_count = 0       # lines we had to skip

for file_name in log_files:
    try:
        log_file = open(file_name, encoding="utf-8", errors="replace")
    except OSError:
        print("cannot open", file_name)
        sys.exit(1)

    for line in log_file:
        # skip empty lines
        if line.strip() == "":
            continue

        # turn the text into a dictionary and take the session id
        # if that fails, count it as a bad line and go to the next one
        try:
            event = json.loads(line)
            session_id = event["session"]
        except:
            bad_count = bad_count + 1
            continue

        good_count = good_count + 1

        # first time we see this session, make an empty record for it
        if session_id not in sessions:
            sessions[session_id] = {
                "ip": "",
                "start": "",
                "end": "",
                "duration": "",
                "closed": "no",
                "fail": 0,
                "success": 0,
                "commands": [],
                "command_times": [],
                "version": "",
                "hassh": ""
            }

        info = sessions[session_id]

        # keep the earliest time as start and the latest time as end
        # .get gives "" if the key is missing
        event_time = event.get("timestamp", "")
        if event_time != "":
            if info["start"] == "" or event_time < info["start"]:
                info["start"] = event_time
            if event_time > info["end"]:
                info["end"] = event_time

        # save the ip if we do not have it yet
        if info["ip"] == "":
            info["ip"] = event.get("src_ip", "")

        # check what kind of event this is
        kind = event.get("eventid", "")

        if kind == "cowrie.login.failed":
            info["fail"] = info["fail"] + 1
        elif kind == "cowrie.login.success":
            info["success"] = info["success"] + 1
        elif kind == "cowrie.command.input":
            info["commands"].append(event.get("input", ""))
            info["command_times"].append(event_time)
        elif kind == "cowrie.client.version":
            info["version"] = event.get("version", "")
        elif kind == "cowrie.client.kex":
            info["hassh"] = event.get("hassh", "")
        elif kind == "cowrie.session.closed":
            info["closed"] = "yes"
            info["duration"] = event.get("duration_ms", "")

    log_file.close()


# ---------- step 3: write one row per session ----------
session_file = open(out_path, "w", newline="", encoding="utf-8")
writer = csv.writer(session_file)

# first row = column names
writer.writerow(["session", "src_ip", "first_time", "last_time", "duration_ms", "has_close",
                 "fail_count", "success_count", "command_count", "avg_gap_sec",
                 "version", "hassh", "commands"])

for session_id in sessions:
    info = sessions[session_id]
    command_count = len(info["commands"])

    # average wait between commands. we need 2 or more commands
    average_gap = ""
    if command_count >= 2:
        first_text = info["command_times"][0]     # [0] = first one
        last_text = info["command_times"][-1]     # [-1] = last one

        # the log ends times with Z (means UTC). change it to +00:00 so python can read it
        first_time = datetime.fromisoformat(first_text.replace("Z", "+00:00"))
        last_time = datetime.fromisoformat(last_text.replace("Z", "+00:00"))

        total_seconds = (last_time - first_time).total_seconds()

        # 3 commands have 2 gaps, so divide by count - 1. keep 2 decimals
        average_gap = round(total_seconds / (command_count - 1), 2)

    # join puts all commands in one text with " ; " between them
    all_commands = " ; ".join(info["commands"])

    writer.writerow([session_id, info["ip"], info["start"], info["end"], info["duration"],
                     info["closed"], info["fail"], info["success"], command_count,
                     average_gap, info["version"], info["hassh"], all_commands])

session_file.close()


# ---------- step 4: write one row per ip ----------
ips = {}        # key = ip, value = info about that ip

for session_id in sessions:
    info = sessions[session_id]
    ip = info["ip"]

    if ip not in ips:
        ips[ip] = {"total": 0, "start": info["start"], "end": info["end"]}

    ips[ip]["total"] = ips[ip]["total"] + 1

    if info["start"] < ips[ip]["start"]:
        ips[ip]["start"] = info["start"]
    if info["end"] > ips[ip]["end"]:
        ips[ip]["end"] = info["end"]

# example: out.csv becomes out_ips.csv
ip_path = out_path.replace(".csv", "_ips.csv")

ip_file = open(ip_path, "w", newline="", encoding="utf-8")
writer = csv.writer(ip_file)
writer.writerow(["src_ip", "sessions", "first_seen", "last_seen"])

for ip in ips:
    writer.writerow([ip, ips[ip]["total"], ips[ip]["start"], ips[ip]["end"]])

ip_file.close()


# show a short summary on screen
print("good events:", good_count)
print("skipped lines:", bad_count)
print("sessions:", len(sessions))
print("ips:", len(ips))
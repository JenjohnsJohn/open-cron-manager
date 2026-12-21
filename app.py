import json
import os
from pathlib import Path
import shlex
import sys
import tempfile


def save(path, data):
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False, encoding="utf-8") as file:
        json.dump(data, file, allow_nan=False)
    os.replace(file.name, path)


def run(folder, command):
    path = folder / STATE
    backup = folder / (STATE + ".backup")
    if command == "restore":
        data = json.loads(backup.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("invalid backup")
        save(path, data)
        return data
    data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    if command == "backup":
        save(backup, data)
        return "backup saved"
    if command == "show":
        return data
    args = shlex.split(command)
    if not args:
        raise ValueError("missing command")
    output = handle(data, *args)
    save(path, data)
    return output


STATE = "open-cron-manager.json"
HELP = "daily NAME HH:MM | next NAME YYYY-MM-DDTHH:MM | remove NAME"

from datetime import datetime, timedelta


def handle(data, action, name, *args):
    if action == "daily":
        clock = datetime.strptime(args[0],"%H:%M")
        data[name] = [clock.hour,clock.minute]
        return f"{clock.minute} {clock.hour} * * *"
    if action == "remove":
        return data.pop(name)
    if action == "next":
        now = datetime.strptime(args[0],"%Y-%m-%dT%H:%M")
        hour,minute = data[name]
        due = now.replace(hour=hour,minute=minute)
        if due <= now:
            due += timedelta(days=1)
        return due.isoformat(timespec="minutes")
    raise ValueError("unsupported operation")


if __name__ == "__main__":
    print(HELP)
    print("show | backup | restore | quit")
    for line in sys.stdin:
        if line.strip() == "quit":
            break
        try:
            print(json.dumps(run(Path.cwd(), line.strip()), ensure_ascii=True))
        except (ValueError, KeyError, TypeError, OSError, IndexError, OverflowError) as error:
            print("Check input or local data:", type(error).__name__)

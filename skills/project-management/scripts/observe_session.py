"""Measure elapsed time of an explicitly launched local session; never infer active effort."""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
from pathlib import Path
import re
import subprocess
import time

ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,79}\Z")


def utc_now():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")


def safe_id(value):
    if not ID.fullmatch(value):
        raise argparse.ArgumentTypeError("Use an opaque identifier (1-80 ASCII letters, digits, dot, underscore or dash).")
    return value


def measure(project, work_item, session, output, command):
    # Exclusive creation before launching; a prior record cannot be overwritten.
    # No command, arguments, environment, stdout, stderr or private prompt is stored.
    fd = os.open(output, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as handle:
        record = {
            "version": 1, "project": project, "workItem": work_item, "session": session,
            "source": "local_process_monotonic_clock",
            "startUtc": utc_now(), "endUtc": None, "sessionElapsedSeconds": None,
            "agentActiveSeconds": None, "humanActiveSeconds": None,
            "ciWaitSeconds": None, "externalWaitSeconds": None,
            "inputTokens": None, "outputTokens": None, "cost": None,
            "processExitCode": None, "outcome": "incomplete",
            "limitation": "Process elapsed time includes idle and wait; not active agent effort or product acceptance."
        }

        def save():
            handle.seek(0)
            json.dump(record, handle, indent=2, allow_nan=False)
            handle.write("\n")
            handle.truncate()
            handle.flush()

        save()
        start = time.monotonic()
        result = 1
        try:
            completed = subprocess.run(command, shell=False, check=False)
            result = completed.returncode
            record["processExitCode"] = result
            record["outcome"] = "process_exited" if result == 0 else "process_failed"
        except KeyboardInterrupt:
            result = 130
            record["outcome"] = "interrupted"
        except OSError:
            result = 127
            record["outcome"] = "launch_failed"
        finally:
            record["sessionElapsedSeconds"] = round(time.monotonic() - start, 6)
            record["endUtc"] = utc_now()
            save()
        return result if result >= 0 else 128 + abs(result)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", required=True, type=safe_id)
    parser.add_argument("--work-item", required=True, type=safe_id)
    parser.add_argument("--session", required=True, type=safe_id)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args(argv)
    command = args.command[1:] if args.command[:1] == ["--"] else args.command
    if not command:
        parser.error("Supply an explicitly chosen local command after --")
    try:
        return measure(args.project, args.work_item, args.session, args.output, command)
    except OSError:
        parser.exit(2, "Cannot create observation file; no existing observation will be overwritten.\n")


if __name__ == "__main__":
    raise SystemExit(main())

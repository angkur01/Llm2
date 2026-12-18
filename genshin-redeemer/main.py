#!/usr/bin/env python3
"""Manual-assisted Genshin Impact code redemption tracker.

Uses HoYoverse's official redemption page. It does not log in, bypass CAPTCHA,
call private APIs, or submit account credentials. You redeem each code yourself.
"""
from __future__ import annotations

import csv
import sys
import webbrowser
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CODES_FILE = ROOT / "codes.txt"
RESULTS_FILE = ROOT / "results.csv"
REDEEM_URL = "https://genshin.hoyoverse.com/en/gift"


def load_codes() -> list[str]:
    if not CODES_FILE.exists():
        CODES_FILE.write_text("# Add one redemption code per line\n", encoding="utf-8")
        print(f"Created {CODES_FILE}. Add codes and run again.")
        return []
    seen: set[str] = set()
    codes: list[str] = []
    for raw in CODES_FILE.read_text(encoding="utf-8").splitlines():
        code = raw.strip()
        if code and not code.startswith("#") and code not in seen:
            seen.add(code)
            codes.append(code)
    return codes


def already_recorded() -> set[str]:
    if not RESULTS_FILE.exists():
        return set()
    with RESULTS_FILE.open(newline="", encoding="utf-8") as f:
        return {row["code"] for row in csv.DictReader(f)}


def record(code: str, status: str, note: str = "") -> None:
    new_file = not RESULTS_FILE.exists()
    with RESULTS_FILE.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["timestamp_utc", "code", "status", "note"])
        if new_file:
            writer.writeheader()
        writer.writerow({
            "timestamp_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "code": code,
            "status": status,
            "note": note,
        })


def main() -> int:
    codes = load_codes()
    if not codes:
        return 0

    done = already_recorded()
    pending = [code for code in codes if code not in done]
    if not pending:
        print("Every code in codes.txt is already recorded.")
        return 0

    print(f"Found {len(pending)} unprocessed code(s).")
    print("Log in to the official HoYoverse page in your browser if needed.")
    input("Press Enter to open the official redemption page... ")
    webbrowser.open(REDEEM_URL)

    for index, code in enumerate(pending, 1):
        print(f"\n[{index}/{len(pending)}] CODE: {code}")
        print("Enter this code on the official page and submit it yourself.")
        print("Then check the in-game mail / page result.")
        while True:
            answer = input("[s]uccess / [e]xpired-or-invalid / [u]sed / [s]kip / [q]uit: ").strip().lower()
            if answer in {"s", "e", "u", "k", "q"}:
                break
            print("Choose s, e, u, k, or q.")
        if answer == "q":
            print("Stopped. Remaining codes are not marked.")
            break
        status = {"s": "success", "e": "expired_or_invalid", "u": "already_redeemed", "k": "skipped"}[answer]
        note = input("Optional note (press Enter to leave blank): ").strip()
        record(code, status, note)
        print(f"Recorded: {status}")

    print(f"\nResults saved to {RESULTS_FILE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

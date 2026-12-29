#!/usr/bin/env python3
"""Verify every pinned sha256 and character count in this repo."""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKS = [
    "company-setup",
    "owner-onboarding",
    "staff-onboarding",
    "monthly-support",
    "company-wiki",
    "realestate-3d",
]


def fingerprint(path: Path) -> tuple[str, int]:
    data = path.read_bytes()
    return hashlib.sha256(data).hexdigest(), len(data.decode("utf-8"))


def fail(errors: list[str], message: str) -> None:
    errors.append(message)


def main() -> int:
    errors: list[str] = []
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    check = (ROOT / "shared/skills/bundle-update-check.md").read_text(encoding="utf-8")
    known = (ROOT / "shared/known-versions.md").read_text(encoding="utf-8")

    for pack in PACKS:
        manifest = json.loads((ROOT / pack / "manifest.json").read_text(encoding="utf-8"))
        bootstrap = (ROOT / pack / "skills" / f"{pack}-bootstrap.md").read_text(encoding="utf-8")
        for item in manifest["files"]:
            rel = item["file"]
            path = (ROOT / pack / rel).resolve()
            sha, chars = fingerprint(path)
            if sha != item["sha256"] or chars != item["chars"]:
                fail(errors, f"manifest {pack} {item['name']}: file {sha} {chars}, manifest {item['sha256']} {item['chars']}")
            if item["sha256"] not in bootstrap or str(item["chars"]) not in bootstrap:
                fail(errors, f"bootstrap {pack} missing pin for {item['name']}")
            repo_rel = path.relative_to(ROOT).as_posix()
            if f"`{repo_rel}`" not in readme or item["sha256"] not in readme:
                fail(errors, f"README missing fingerprint for {repo_rel}")
            if item["name"] not in {"bundle-update-check", "kllei-tzevet"}:
                if item["sha256"] not in check:
                    fail(errors, f"update check missing pin for {item['name']}")
            if item["name"] == "kllei-tzevet" and item["sha256"] in check:
                fail(errors, "update check must not pin kllei-tzevet as an install candidate")
            row = f"| {item['name']} | 1.29 | 1.29 | {item['sha256']} | {item['chars']} |"
            if item["name"] == "wiki-untrusted-inbound":
                row = f"| wiki-untrusted-inbound | 1.20 | 1.29 | {item['sha256']} | {item['chars']} |"
            if item["name"] in {"kllei-tzevet", "bot-move-summary", "bundle-update-check"}:
                # Unchanged skills keep their earlier row. The check skill cannot
                # list its own current hash in known-versions without a cycle,
                # because the check skill pins the known-versions hash.
                continue
            if f"| {item['sha256']} | {item['chars']} |" not in known:
                fail(errors, f"known-versions missing current fingerprint for {item['name']}")

        known_sha, known_chars = fingerprint(ROOT / "shared/known-versions.md")
        if known_sha not in bootstrap or str(known_chars) not in bootstrap:
            fail(errors, f"bootstrap {pack} known-versions pin mismatch")
        if "v2026.12.29b" not in bootstrap:
            fail(errors, f"bootstrap {pack} is not pinned to v2026.12.29b")
        if "manifest.json" not in bootstrap or "never read them from manifest.json" not in bootstrap:
            fail(errors, f"bootstrap {pack} does not forbid reading manifest.json")
        if "before any write" not in bootstrap or "One yes covers this whole run" not in bootstrap:
            fail(errors, f"bootstrap {pack} does not ask once before any write")
        if "Roll back every skill this run already changed" not in bootstrap:
            fail(errors, f"bootstrap {pack} does not roll back every skill changed in the run")
        if "for every skill this run created, remove that new skill" not in bootstrap:
            fail(errors, f"bootstrap {pack} does not undo skills created in the run")

    # First Sitting pins in the README must still match the files.
    for rel, sha, chars in [
        ("first-sitting/skills/trust-rules-kllei-emun.md", "e63812e86b16305e6a168ca645a0f6d5068fe6d3022ac95ff1b5a84eb1c80ce7", 9362),
        ("first-sitting/skills/company-kit.md", "5b3296002d7b945a8904ef174f4f61970a93e3a24cb975913003d168c82dc31e", 17893),
        ("first-sitting/skills/getting-started.md", "a732237320592f862c3d65944ccc303d57b0a1f5c29eb451a05ccc8ce99800d2", 910),
        ("first-sitting/skills/first-sitting-v7.md", "fd66182da3f9938d21d7eb1079345c3ad73af9fc443b6de4003b5489984e1585", 37327),
    ]:
        got_sha, got_chars = fingerprint(ROOT / rel)
        if (got_sha, got_chars) != (sha, chars):
            fail(errors, f"First Sitting file changed unexpectedly: {rel}")

    # Check-skill table rows must match files.
    for line in check.splitlines():
        match = re.match(r"- (\S+) \| \S+ \| ([0-9a-f]{64}) \| (\d+)$", line)
        if not match:
            continue
        rel, sha, chars = match.group(1), match.group(2), int(match.group(3))
        got_sha, got_chars = fingerprint(ROOT / rel)
        if (got_sha, got_chars) != (sha, chars):
            fail(errors, f"update check pin mismatch for {rel}: file {got_sha} {got_chars}")

    if "EXPECTED_TABLE" in check:
        fail(errors, "update check still has the placeholder table")
    if "kllei-tzevet |" in check or "| kllei-tzevet |" in check:
        fail(errors, "update check table still lists kllei-tzevet")
    for needle in [
        "do not download it for install",
        "Every end state records the offered tag",
        "exactly one weekly update check and one state record",
        "handoffs/update-check/state.md",
    ]:
        if needle not in check:
            fail(errors, f"update check missing required rule: {needle}")

    if errors:
        print("FAIL")
        for item in errors:
            print(item)
        return 1
    print("OK: manifests, bootstraps, update check, known-versions, and README fingerprints match the files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

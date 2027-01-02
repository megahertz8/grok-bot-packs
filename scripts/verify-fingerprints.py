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
            row = f"| {item['name']} | 1.30.1 | 1.30.1 | {item['sha256']} | {item['chars']} |"
            if item["name"] == "wiki-untrusted-inbound":
                row = f"| wiki-untrusted-inbound | 1.20 | 1.30.1 | {item['sha256']} | {item['chars']} |"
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
        if "v2027.01.02" not in bootstrap:
            fail(errors, f"bootstrap {pack} is not pinned to v2027.01.02")
        if "manifest.json" not in bootstrap or "never read them from manifest.json" not in bootstrap:
            fail(errors, f"bootstrap {pack} does not forbid reading manifest.json")
        if "before any write" not in bootstrap or "One yes covers this whole run" not in bootstrap:
            fail(errors, f"bootstrap {pack} does not ask once before any write")
        if "Roll back every skill this run already changed" not in bootstrap:
            fail(errors, f"bootstrap {pack} does not roll back every skill changed in the run")
        if "for every skill this run created, remove that new skill" not in bootstrap:
            fail(errors, f"bootstrap {pack} does not undo skills created in the run")
        if pack != "realestate-3d" and "If there is such a row and the skill is kllei-tzevet, do not mark it for replacement" not in bootstrap:
            fail(errors, f"bootstrap {pack} does not leave a known older kllei-tzevet unchanged")
        if pack != "realestate-3d" and "If the list fails its check, or there is no such row, the installed copy is unknown" not in bootstrap:
            fail(errors, f"bootstrap {pack} does not stop on an unknown installed skill")

    # First Sitting pins in the README must still match the files.
    for rel, sha, chars in [
        ("first-sitting/skills/trust-rules-kllei-emun.md", "c12adf866c079c5eac1d83a74c8a0ca6a5b4edd345ff08bb6625aa271738dedc", 9817),
        ("first-sitting/skills/company-kit.md", "cfdadf098403980673acf29f23a92768e23f68f020f96aa356709dead68dca02", 18609),
        ("first-sitting/skills/getting-started.md", "6b1150ceb3157b8c6a9e99537aa87b4b554a154d29686b91e14337ac8da9d1c8", 910),
        ("first-sitting/skills/first-sitting-v7.md", "6756ea1fcd4fbe66a00851703524c5f3f7ed51f9f336a07295fd03803768a952", 37327),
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

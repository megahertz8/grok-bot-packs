#!/usr/bin/env python3
"""Verify every pinned sha256 and character count in this repo."""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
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
            if item["name"] == "bundle-update-check":
                # The check skill pins the known-versions hash, so its own
                # current fingerprint cannot be listed there without a cycle.
                # Every previously released copy must still be listed, or a
                # bootstrap treats that installed copy as unknown and stops.
                continue
            if f"| {item['sha256']} | {item['chars']} |" not in known:
                fail(errors, f"known-versions missing current fingerprint for {item['name']}")

        known_sha, known_chars = fingerprint(ROOT / "shared/known-versions.md")
        if known_sha not in bootstrap or str(known_chars) not in bootstrap:
            fail(errors, f"bootstrap {pack} known-versions pin mismatch")
        if "v2027.01.02c" not in bootstrap:
            fail(errors, f"bootstrap {pack} is not pinned to v2027.01.02c")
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

    rules = (ROOT / "first-sitting/skills/trust-rules-kllei-emun.md").read_text(encoding="utf-8")
    title = re.search(r"^# כללי אמון, גרסה (\d+)\s*$", rules, re.M)
    version = re.search(r"^גרסה: (\d+)\s*$", rules, re.M)
    if not title or not version or title.group(1) != version.group(1):
        fail(errors, "trust-rules version line does not match its title")

    # First Sitting pins in the README must still match the files.
    for rel, sha, chars in [
        ("first-sitting/skills/trust-rules-kllei-emun.md", "90237e658028f79a66bae2637c629b3aea32b3ca557f148a6b7d9bfa63a7d315", 11270),
        ("first-sitting/skills/company-kit.md", "28d908aa790b5ae5cd608619e24670dc0a91080a5a36d383c89f87ab283a5efd", 19834),
        ("first-sitting/skills/getting-started.md", "6d326221cdb4bfbc190e17a36d626ad73023cf2ec8ae5d94d470c1bc02e4f432", 910),
        ("first-sitting/skills/first-sitting-v7.md", "c99f9fa49f17d5fae7de1e562c8d03e29cd0622a073f3ac3c1ae9fe9a3e97db2", 38261),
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

    # Every fingerprint published on a release tag, for a skill a bootstrap
    # installs, must be in known-versions. The current unreleased
    # bundle-update-check hash is the one exception, because of the cycle above.
    bootstrap_skills = {
        "kllei-tzevet",
        "company-kit-team",
        "bot-move-summary",
        "onboarding-handoff",
        "bundle-update-check",
        "company-setup",
        "company-setup-getting-started",
        "owner-onboarding",
        "owner-onboarding-getting-started",
        "staff-onboarding",
        "staff-onboarding-getting-started",
        "monthly-support",
        "monthly-support-getting-started",
        "company-wiki",
        "company-wiki-getting-started",
        "wiki-proposal-format",
        "wiki-untrusted-inbound",
        "realestate-3d-listing-to-model",
        "realestate-3d-walkthrough-measurements",
        "realestate-3d-tel-aviv-building-file",
        "realestate-3d-getting-started",
    }
    tags = subprocess.check_output(["git", "tag", "--list"], cwd=ROOT, text=True).split()
    if "v2026.12.29c" not in tags:
        fail(errors, "release tags are missing; cannot check published fingerprints")
    current_check_sha, current_check_chars = fingerprint(ROOT / "shared/skills/bundle-update-check.md")
    seen: set[tuple[str, str, int]] = set()
    for tag in tags:
        listing = subprocess.check_output(["git", "ls-tree", "-r", "--name-only", tag], cwd=ROOT, text=True)
        for rel in listing.splitlines():
            if "/skills/" not in rel or not rel.endswith(".md") or rel.endswith("-bootstrap.md"):
                continue
            name = Path(rel).stem
            if name not in bootstrap_skills:
                continue
            data = subprocess.check_output(["git", "show", f"{tag}:{rel}"], cwd=ROOT)
            sha = hashlib.sha256(data).hexdigest()
            chars = len(data.decode("utf-8"))
            key = (name, sha, chars)
            if key in seen:
                continue
            seen.add(key)
            if name == "bundle-update-check" and sha == current_check_sha and chars == current_check_chars:
                continue
            if f"| {sha} | {chars} |" not in known:
                fail(errors, f"known-versions missing published fingerprint for {name} at {tag}")

    required_prev = "| bundle-update-check | 1.30 | 1.30 | 3b0dcf754dabab7de003cc075a0ab6b5120caa4705d081f15fbdaeb626d4eaa7 | 12319 |"
    if required_prev not in known:
        fail(errors, "known-versions missing the published 1.30 bundle-update-check row")

    if errors:
        print("FAIL")
        for item in errors:
            print(item)
        return 1
    print("OK: manifests, bootstraps, update check, known-versions, and README fingerprints match the files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

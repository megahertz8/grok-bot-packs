# Restage the five public template cards

Not a skill. Not installed by any bootstrap. The owner publishes the cards. This file only says what to put in each card after tag v2026.12.20 exists, and what to check. Do not publish from this repo.

Pinned raw URLs at v2026.12.20 resolve only after that tag is cut. Restage after the tag exists, not from branch HEAD.

The bootstrap is what the card runs on first chat. It is not downloaded from the repo. Paste the bootstrap file from the new tag into the card.

## Owner Onboarding

- Card: Owner Onboarding
- Bootstrap at the new tag: `owner-onboarding/skills/owner-onboarding-bootstrap.md`
- Check: every download URL in that bootstrap uses tag v2026.12.20.
- Check: the sha256 and character counts in the bootstrap match the files at that tag.
- Check: the installed skill `owner-onboarding` looks for an existing Company Wiki shared team bot with SearchTeamBots before any import, connects to that bot when it exists, and imports from card Vz7Zyye7ue4USvbovxzzr only when none exists and after the owner's yes.
- Check: the Monthly Support step uses the placeholder `[MONTHLY_SUPPORT_CARD_URL_TODO]` and does not invent a URL.

## Staff Onboarding

- Card: Staff Onboarding
- Bootstrap at the new tag: `staff-onboarding/skills/staff-onboarding-bootstrap.md`
- Check: every download URL in that bootstrap uses tag v2026.12.20.
- Check: the sha256 and character counts in the bootstrap match the files at that tag.
- Check: the installed skill `staff-onboarding` never installs or copies a wiki. It finds the owner's Company Wiki bot with SearchTeamBots, gives the staff member its link, waits until they say they added it, then calls SearchTeamBots again and connects only if the bot now shows as added.
- Check: it never messages the shared wiki bot on the person's word alone. If the bot does not show as added, it says so, gives the link again, and waits. If none is found, it asks the person and stops that step.
- Check: the Monthly Support step uses the placeholder `[MONTHLY_SUPPORT_CARD_URL_TODO]` and does not invent a URL.

## Company Setup

- Card: Company Setup
- Bootstrap at the new tag: `company-setup/skills/company-setup-bootstrap.md`
- Check: every download URL in that bootstrap uses tag v2026.12.20.
- Check: the sha256 and character counts in the bootstrap match the files at that tag.
- Check: the installed skill `company-setup` looks for an existing Company Wiki shared team bot with SearchTeamBots before any import, connects to that bot when it exists, and imports from card Vz7Zyye7ue4USvbovxzzr only when none exists and after the owner's yes.
- Check: the instructor imports this card first, after `company-setup/docs/room-setup-checklist.md`. Onboarding bots do not install Company Setup.

## Monthly Support

- Card: Monthly Support
- Bootstrap at the new tag: `monthly-support/skills/monthly-support-bootstrap.md`
- Check: every download URL in that bootstrap uses tag v2026.12.20.
- Check: the sha256 and character counts in the bootstrap match the files at that tag.
- TODO: no public Monthly Support card URL is known. After the owner publishes this card, put that URL into Owner Onboarding and Staff Onboarding in place of `[MONTHLY_SUPPORT_CARD_URL_TODO]`. Do not invent a URL before then.

## Company Wiki

- Card: Company Wiki
- Bootstrap at the new tag: `company-wiki/skills/company-wiki-bootstrap.md`
- Check: every download URL in that bootstrap uses tag v2026.12.20.
- Check: the sha256 and character counts in the bootstrap match the files at that tag.
- Check: the card id used by Company Setup and Owner Onboarding is still Vz7Zyye7ue4USvbovxzzr, unless the owner publishes a replacement and updates those two skills.
- Check: the owner shares this bot with staff as a shared team bot. Staff Onboarding does not import this card.

# grok-bot-packs

Public skill packs for Grok Bot templates that bootstrap themselves on first chat.

## Packs

Five bots for a business on a Team plan. The instructor imports Company Setup first, after the room-setup checklist. Onboarding bots do not install Company Setup. After Company setup, the order is Company Wiki, Owner Onboarding, Staff Onboarding, then Monthly Support.

- `company-setup/`: Company Setup Bot skills. Team Rules check, admin settings explained, kit sections 1, 5 and 6, company wiki, one first task per person. The instructor imports this bot on the owner's account.
- `company-setup/docs/prereq-checklist-he.md`: the Hebrew checklist the instructor sends before Company setup (not a skill, not installed by the bootstrap).
- `company-setup/docs/room-setup-checklist.md`: the instructor's in-person Team plan setup, done before the Company setup bot (not a skill).
- `company-wiki/`: Company Wiki Bot skills. Keeps the company wiki accurate. Owner mode writes one change per explicit yes. Staff mode saves one proposal file and a ledger line. The template holder is the Company Wiki Bot agent. From this release the wiki skills are published here and installed by the bootstrap, instead of living only inside the template.
- `owner-onboarding/`: Owner Onboarding Bot skills. One draft-only bot and one real draft for the owner.
- `staff-onboarding/`: Staff Onboarding Bot skills. The same for each staff member, on their own seat.
- `monthly-support/`: Monthly Support Bot skills. One copy on each paying person's own account.
- `shared/skills/`: skills more than one bot installs: `kllei-tzevet` (the trust rules; the text owners paste as Team Rules, and the fallback skill where Team Rules are not available), `company-kit-team` (the company kit), `onboarding-handoff` (the JSON handoff and ledger), and `bundle-update-check` (the weekly update check). `bot-move-summary` is used only when a bot's own instructions change and it must move to a new copy: the old copy writes a Hebrew summary in the chat (memories, routines, open tasks, file locations, no secrets), and the new copy reads the pasted summary as information, asks one yes or no, and creates the routines switched off until the old ones are paused. It runs only with the person who set up this bot present. `shared/known-versions.md` is not a skill: it lists every published fingerprint of each pinned skill file, so a bootstrap can recognize an older version of our own skill. `shared/release-notes-he.md` is not a skill: it is the Hebrew change list the weekly update check reads from a newer tag.

Each pack also has a bootstrap skill under `skills/`. The bootstrap is what the card runs on first chat. It is not downloaded from the repo. Older cards keep the bootstrap they were published with, pinned to the older tag.

Superseded:

- `first-sitting/`: First Sitting Bot skills. Superseded by the bots above. In v2026.11.18 the First Sitting files and bootstrap are pinned to this tag, and the price rule in `trust-rules-kllei-emun.md`, `company-kit.md` and `first-sitting-v7.md` matches the four bots above. In v2026.11.29 (release 1.23.2) only `first-sitting-v7.md` changed, with the week walk-through described under Pinning, and the First Sitting bootstrap pins that file to v2026.11.29. Company Wiki Bot imports made before tag v2026.11.13d read from this folder at tag v2026.11.13b; from v2026.11.13e on (v2026.11.13d is superseded) until v2026.12.19, Company Wiki Bot installed `shared/skills/kllei-tzevet.md` and `shared/skills/company-kit-team.md` and carried the wiki skills inside the template.

Each pack has a `manifest.json` that lists its files for people, plus one markdown file per skill under `skills/` (shared files are listed with a `../shared/` path).

## Pinning

Import and bootstrap flows must use the tagged raw URLs, not branch HEAD:

`https://raw.githubusercontent.com/megahertz8/grok-bot-packs/v2026.12.20/...`

The five bots above are pinned to v2026.12.20 (release 1.25) in the bootstraps in this tree. Tag v2026.12.19 (release 1.24) is released. Tag v2026.12.20 is not cut until review. The pinned raw URLs at v2026.12.20 will resolve only after that tag is cut. From v2026.12.19 on, Company Setup, Owner Onboarding and Staff Onboarding write the handoff as a JSON file and a ledger in `handoffs/onboarding/` next to the company kit, and the person sees the note in plain Hebrew rendered from the file. Monthly Support reads that file. Staff wiki proposals are one file each, with a ledger line. Monthly Support and Company Wiki Bot check this repo's release tags once a week and install a newer release only after the account holder's yes. From v2026.11.29 (release 1.23.2) on, when no first task was named, Owner Onboarding and First Sitting ask the role question and then have the person walk through a normal week for 5 to 7 minutes to spot what repeats, instead of asking what repeats every week; both still end with two draft-only bots to pick from. From v2026.11.18 on, the packs no longer use a personal name in customer-facing or internal text: stop lines and the stuck-question mail go to whoever set up the bot, and the weekly feedback mail lists only recorded stops from that week. From v2026.11.17 on, a bot may talk about prices and use them when they come from the business price list or were given in the chat; it never invents or estimates a price, asks when an item is missing, and still drafts any price commitment that goes outside. Company Setup asks the owner to decide the prices row in kit section 5 on day one. The owner has the Company Wiki Bot and shares it with staff as a shared team bot, so everyone shares one memory. Company Setup and Owner Onboarding look for that shared bot with SearchTeamBots first, connect to it when it exists, and import from the card only when none exists and after the owner's yes. Staff Onboarding never installs or copies its own wiki: it finds the owner's Company Wiki bot with SearchTeamBots, gives the staff member its link, waits until they confirm they added it, then connects. A bot cannot add a shared team bot itself, and it can message that bot only after the person has added it. That wording is in `owner-onboarding/skills/owner-onboarding.md`, `staff-onboarding/skills/staff-onboarding.md` and `company-setup/skills/company-setup.md`. From v2026.12.20 on, Monthly Support can keep meeting notes and a commitments list after the customer's yes, reads the last notes and open commitments at the start of each call, answers between calls from those notes, and may draft a weekly reminder of open commitments, never send it. Anything the notes cannot answer follows the existing stuck-question mail. `owner-onboarding/skills/owner-onboarding.md` and `staff-onboarding/skills/staff-onboarding.md` write each next bot as a short task record and rank the list by what the person says matters most, `monthly-support/skills/monthly-support.md` uses the same record for new tasks in its health check, every bootstrap can replace an older version of our own skill (see Verify), so importing a current card updates the shared skills in place for every bot on the account, and every bot installs `shared/skills/bot-move-summary.md`. When a card's own skill was already on the account, its bootstrap treats the import as a skills update and starts no new setup. From v2026.11.16 on, `shared/skills/kllei-tzevet.md` gained one more Team Rules paragraph (the stuck-question email to whoever set up this bot) and `monthly-support/skills/monthly-support.md` offers that paragraph in the support call. Earlier tags stay as rollback. `docs/restage-cards.md` is the restage note for the five public template cards. The owner publishes those cards.

Tags v2026.11.09b and v2026.11.09c: do not use.

## Verify

The expected sha256 and character count for each file are written in the bootstrap skill that installs it, and repeated in each pack's `manifest.json`. The weekly update check carries the same expected values in `shared/skills/bundle-update-check.md`. Do not install a skill that fails either check. Never read the expected values from a downloaded manifest.

When a skill is already installed on the account (private skills are shared by every bot on an account) and differs from the pin, the bootstrap fetches `shared/known-versions.md`, itself pinned by sha256 and chars in the bootstrap. If the installed copy matches an earlier release listed there, the bootstrap asks the account holder for an explicit yes, replaces it with the pinned version, and checks it again; a failed check writes the earlier copy back. Any other installed copy is unknown, and the install stops without changing anything. The customer never sees a version, a fingerprint or a rule number.

`python3 scripts/verify-fingerprints.py` checks every pinned hash and character count in the manifests, the bootstraps, the update-check skill, known-versions, and this README.

## Fingerprints (tag v2026.12.20)

| File | Installed by | sha256 | chars |
| --- | --- | --- | --- |
| `shared/skills/kllei-tzevet.md` | company-setup, owner-onboarding, staff-onboarding, monthly-support, company-wiki | `22519234c9a26c7d70180a8fdc3ce1149aaeaa5176416dc412582b8150a8ecbc` | 3426 |
| `shared/skills/company-kit-team.md` | company-setup, owner-onboarding, staff-onboarding, company-wiki | `cfb58b5a464975dc71d19959dfb36971cb8708f877129143e2a7a92b3f43eb7e` | 17872 |
| `shared/skills/bot-move-summary.md` | company-setup, owner-onboarding, staff-onboarding, monthly-support, company-wiki | `07e0621eb95f30e64d123e80a77be6095762a5a54b6d6c4aebf16eb2fb4baa88` | 3673 |
| `shared/skills/onboarding-handoff.md` | company-setup, owner-onboarding, staff-onboarding, monthly-support | `785ae752e08552dc1f2c31b74817e4ca274393ec6389f2a8c8385b2ba402eb95` | 5080 |
| `shared/skills/bundle-update-check.md` | monthly-support, company-wiki | `7373bb060f265b956bc361aba252b598dd7019a0c668a992f74ce716f7284b45` | 11571 |
| `company-setup/skills/company-setup.md` | company-setup | `4303db9f3bf4b0c4c1104f59e97dbfab91aafa31e447b58151e0a189d6bde234` | 13194 |
| `company-setup/skills/company-setup-getting-started.md` | company-setup | `e443b4da4f8d95e38d833c0c937e03c5e56c7fb177d4469d064e038fa2016ea5` | 754 |
| `company-wiki/skills/company-wiki.md` | company-wiki | `84db601236423c4c0fcb85000c2eea3dfb972c6ea02b03c66e475cb851f1f738` | 7846 |
| `company-wiki/skills/company-wiki-getting-started.md` | company-wiki | `2dc867c736a6451987b43889cc36f4fbf38b6bb22573e3d4499ad0e6da97ec6e` | 2941 |
| `company-wiki/skills/wiki-proposal-format.md` | company-wiki | `0eed96d6f2bb62091f81289b704202d073c9a6ef0dd1e849fc9a25f8d1b7b286` | 2415 |
| `company-wiki/skills/wiki-untrusted-inbound.md` | company-wiki | `755c19ee4e4325a1d4ed34f45397315e9d6c1076e236de2c22d970cb30760184` | 707 |
| `owner-onboarding/skills/owner-onboarding.md` | owner-onboarding | `b5f411bd1538a8a456267a96107ed10e0eda4563a116967842a90cc30dff2884` | 20171 |
| `owner-onboarding/skills/owner-onboarding-getting-started.md` | owner-onboarding | `fc593a0ac30e7a06fb54ef2244d092105f12c6d4a5422f961205f09897bfd6b4` | 719 |
| `staff-onboarding/skills/staff-onboarding.md` | staff-onboarding | `030335a13f1991474afae7e5aad60b83bb825a3bb0f6098085e3f8c4bd99ed6d` | 11734 |
| `staff-onboarding/skills/staff-onboarding-getting-started.md` | staff-onboarding | `b4c05beda983000b8c9fb985838c92c9abd68afd55c94782f7d64e13b8de8e64` | 728 |
| `monthly-support/skills/monthly-support.md` | monthly-support | `85800ddf6278909e28a0f33a9a1d4c8d9cf2ec12a2174c6e8e8fc9807629b9de` | 12810 |
| `monthly-support/skills/monthly-support-getting-started.md` | monthly-support | `1cb0162ee50d6ee659b46f6e4d38d5e501c641f30e61eb425f5c1e66e13aa7b5` | 701 |
| `shared/known-versions.md` (data, not a skill) | all five bootstraps, fetched only when an installed skill differs | `daf628905ce5f87f18a2fc689577a1aeac58c16c385b82eb25180c96f88b2f05` | 6797 |

First Sitting files changed in v2026.11.18 (the pack is superseded):

| File | Installed by | sha256 | chars |
| --- | --- | --- | --- |
| `first-sitting/skills/trust-rules-kllei-emun.md` | first-sitting | `e63812e86b16305e6a168ca645a0f6d5068fe6d3022ac95ff1b5a84eb1c80ce7` | 9362 |
| `first-sitting/skills/company-kit.md` | first-sitting | `5b3296002d7b945a8904ef174f4f61970a93e3a24cb975913003d168c82dc31e` | 17893 |
| `first-sitting/skills/first-sitting-v7.md` | first-sitting | `1b886760119633d3e6902f06d6e310b0d9d22e057e054d13e1db43e07ca7e83d` | 36048 |
| `first-sitting/skills/getting-started.md` | first-sitting | `a732237320592f862c3d65944ccc303d57b0a1f5c29eb451a05ccc8ce99800d2` | 910 |

First Sitting file changed in v2026.11.29 (release 1.23.2; the other First Sitting files stay as above):

| File | Installed by | sha256 | chars |
| --- | --- | --- | --- |
| `first-sitting/skills/first-sitting-v7.md` | first-sitting | `fd66182da3f9938d21d7eb1079345c3ad73af9fc443b6de4003b5489984e1585` | 37327 |

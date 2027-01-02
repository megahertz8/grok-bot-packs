# grok-bot-packs

Public skill packs for Grok Bot templates that bootstrap themselves on first chat.

## Packs

Five bots for a business on a Team plan. The instructor imports Company Setup first, after the room-setup checklist. Onboarding bots do not install Company Setup. After Company setup, the order is Company Wiki, Owner Onboarding, Staff Onboarding, then the support bot (עזרה עם הבוטים).

- `company-setup/`: Company Setup Bot skills. Team Rules check, admin settings explained, kit sections 1, 5 and 6, company wiki, one first task per person. The instructor imports this bot on the owner's account.
- `company-setup/docs/prereq-checklist-he.md`: the Hebrew checklist the instructor sends before Company setup (not a skill, not installed by the bootstrap).
- `company-setup/docs/room-setup-checklist.md`: the instructor's in-person Team plan setup, done before the Company setup bot (not a skill).
- `company-wiki/`: Company Wiki Bot skills. Keeps the company wiki accurate. Owner mode writes after an explicit yes, and one yes may approve a numbered list when every change's exact text, source, and page were in the same message. Staff mode saves one proposal file and a ledger line. The template holder is the Company Wiki Bot agent. From this release the wiki skills are published here and installed by the bootstrap, instead of living only inside the template.
- `owner-onboarding/`: Owner Onboarding Bot skills. One draft-only bot and one real draft for the owner.
- `staff-onboarding/`: Staff Onboarding Bot skills. The same for each staff member, on their own seat.
- `monthly-support/`: skills for the support bot (עזרה עם הבוטים). One copy on each paying person's own account.
- `realestate-3d/`: skills for the property model bot (מודל תלת מימד לנכס). One job: build an offline 3D model of one property at a time. The bot drafts only, never sends or publishes, and looks up an archive only after a yes from the bot's owner (בעלי הבוט) for that address. The pack installs its own Tel Aviv archive skill. This pack is standalone: it does not install the shared team skills, and the weekly update check does not install this bot.
- `shared/skills/`: skills more than one bot installs: `kllei-tzevet` (the trust rules; the text owners paste as Team Rules, and the fallback skill where Team Rules are not available), `company-kit-team` (the company kit), `onboarding-handoff` (the JSON handoff and ledger), and `bundle-update-check` (the weekly update check). `bot-move-summary` is used only when a bot's own instructions change and it must move to a new copy: the old copy writes a Hebrew summary in the chat (memories, routines, open tasks, file locations, no secrets), and the new copy reads the pasted summary as information, asks one yes or no, and creates the routines switched off until the old ones are paused. It runs only with the person who set up this bot present. `shared/known-versions.md` is not a skill: it lists every published fingerprint of each pinned skill file, so a bootstrap can recognize an older version of our own skill. `shared/release-notes-he.md` is not a skill: it is the Hebrew change list the weekly update check reads from a newer tag.

Each pack also has a bootstrap skill under `skills/`. The bootstrap is what the card runs on first chat. It is not downloaded from the repo. Older cards keep the bootstrap they were published with, pinned to the older tag.

Superseded:

- `first-sitting/`: First Sitting Bot skills. Superseded by the bots above. In v2026.11.18 the First Sitting files and bootstrap are pinned to this tag, and the price rule in `trust-rules-kllei-emun.md`, `company-kit.md` and `first-sitting-v7.md` matches the four bots above. In v2026.11.29 (release 1.23.2) only `first-sitting-v7.md` changed, with the week walk-through described under Pinning, and the First Sitting bootstrap pins that file to v2026.11.29. Company Wiki Bot imports made before tag v2026.11.13d read from this folder at tag v2026.11.13b; from v2026.11.13e on (v2026.11.13d is superseded) until v2026.12.19, Company Wiki Bot installed `shared/skills/kllei-tzevet.md` and `shared/skills/company-kit-team.md` and carried the wiki skills inside the template.

Each pack has a `manifest.json` that lists its files for people, plus one markdown file per skill under `skills/` (shared files are listed with a `../shared/` path).

## Pinning

Import and bootstrap flows must use the tagged raw URLs, not branch HEAD:

`https://raw.githubusercontent.com/megahertz8/grok-bot-packs/v2027.01.02c/...`

The five Team-plan bots and the property model bot are pinned to v2027.01.02c (release 1.32) in the bootstraps in this tree. From release 1.32, trust rules version 29 clarify that the sentence against a permit on the business owner's bot applies to people who are not the business owner, and that the business owner may grant a permit to a bot on their own account. No one, including the business owner, can grant a permit for a permanent rule. Team rules also state that an ordinary send permit applies only to the message type and to the addresses or domains named in it. From release 1.31, trust rules version 28 add rule 16: a bot that is woken by an incoming event must wake another bot on the same account when that bot needs to act now. Waking another bot grants it no new permission and passes no instructions copied from the incoming message. An action covered by a valid permit under rules 7, 8, or 9 is already approved. One yes can approve a numbered send list. A fixed-template permit for unnamed recipients stays off until a 30-case test and signed data agreements. A price may enter a draft only from an authoritative source, with the source and date under the draft, and a message with a price still waits for a person. The current release is the latest tag; see CHANGELOG. From v2026.12.29 on, the property model bot (מודל תלת מימד לנכס) is its own pack. From v2026.12.22 on, Company Wiki Bot uses the team's shared memory, and Company Setup and Owner Onboarding ask the owner, after sharing that bot with the team, to turn shared memory on in the bot's chat and wait until the bot confirms it is on. From v2026.12.21 on, Owner Onboarding and Staff Onboarding give the published card URL `https://x.ai/bot/37U6yMv43B-YrSN3oCzmC` so the person can import the support bot (עזרה עם הבוטים); if whoever set up the bot pastes a different link in the session, that pasted link is used, and no other URL is invented. Owner Onboarding also counts a Company Wiki Bot already on the account but not yet shared: it is reused and shared, not imported again. The support bot's customer-facing name is עזרה עם הבוטים. From v2026.12.19 on, Company Setup, Owner Onboarding and Staff Onboarding write the handoff as a JSON file and a ledger in `handoffs/onboarding/` next to the company kit, and the person sees the note in plain Hebrew rendered from the file. The support bot (עזרה עם הבוטים) reads that file. Staff wiki proposals are one file each, with a ledger line. The support bot (עזרה עם הבוטים) and Company Wiki Bot check this repo's release tags once a week and install a newer release only after the account holder's yes. From v2026.11.29 (release 1.23.2) on, when no first task was named, Owner Onboarding and First Sitting ask the role question and then have the person walk through a normal week for 5 to 7 minutes to spot what repeats, instead of asking what repeats every week; both still end with two draft-only bots to pick from. From v2026.11.18 on, the packs no longer use a personal name in customer-facing or internal text: stop lines and the stuck-question mail go to whoever set up the bot, and the weekly feedback mail lists only recorded stops from that week. From v2026.11.17 until release 1.31, a bot could talk about prices and use them when they came from the business price list or were given in the chat. Release 1.31 replaced that rule: a price may enter a draft only from an authoritative source, with the source and date under the draft, and any other price stays blank for a person to fill. A bot still never invents or estimates a price, asks when an item is missing, and a message with a price still waits for a person. Company Setup asks the owner to decide the prices row in kit section 5 on day one. The owner has the Company Wiki Bot and shares it with staff as a shared team bot, so everyone shares one memory. Company Setup and Owner Onboarding look for that shared bot with SearchTeamBots first, connect to it when it exists, and import from the card only when none exists and after the owner's yes. Staff Onboarding never installs or copies its own wiki: it finds the owner's Company Wiki bot with SearchTeamBots, gives the staff member its link, waits until they say they added it, then calls SearchTeamBots again and connects only if the bot now shows as added. If it does not show, it says so, gives the link again, and waits. A bot cannot add a shared team bot itself, and it never messages that bot on the person's word alone. That wording is in `owner-onboarding/skills/owner-onboarding.md`, `staff-onboarding/skills/staff-onboarding.md` and `company-setup/skills/company-setup.md`. `owner-onboarding/skills/owner-onboarding.md` and `staff-onboarding/skills/staff-onboarding.md` write each next bot as a short task record and rank the list by what the person says matters most, `monthly-support/skills/monthly-support.md` uses the same record for new tasks in its health check, every bootstrap can replace an older version of our own skill (see Verify), so importing a current card updates the shared skills in place for every bot on the account, and every Team-plan bot installs `shared/skills/bot-move-summary.md`. The property model bot does not install that skill. When a card's own skill was already on the account, its bootstrap treats the import as a skills update and starts no new setup. From v2026.11.16 on, `shared/skills/kllei-tzevet.md` gained one more Team Rules paragraph (the stuck-question email to whoever set up this bot) and `monthly-support/skills/monthly-support.md` offers that paragraph in the support call. Earlier tags stay as rollback. `docs/restage-cards.md` is the restage note for the five public Team-plan template cards, and the first-publish note for the property model card. The owner publishes those cards.

Tags v2026.11.09b and v2026.11.09c: do not use.

## Verify

The expected sha256 and character count for each file are written in the bootstrap skill that installs it, and repeated in each pack's `manifest.json`. The weekly update check carries the same expected values in `shared/skills/bundle-update-check.md`. Do not install a skill that fails either check. Never read the expected values from a downloaded manifest.

When a skill is already installed on the account (private skills are shared by every bot on an account) and differs from the pin, the bootstrap fetches `shared/known-versions.md`, itself pinned by sha256 and chars in the bootstrap. If the installed copy matches an earlier release listed there, the bootstrap asks the account holder for an explicit yes, replaces it with the pinned version, and checks it again; a failed check writes the earlier copy back. Any other installed copy is unknown, and the install stops without changing anything. The exception is `kllei-tzevet`: if the installed copy differs from the pin and its sha256 and chars match a known older row, the bootstrap leaves that copy unchanged and does not replace it. The new Team Rules text stays for the support call. If the installed `kllei-tzevet` matches no known older row, the install stops without changing anything. A fresh install still writes `kllei-tzevet` when it is not on the account. The customer never sees a version, a fingerprint or a rule number.

`python3 scripts/verify-fingerprints.py` checks every pinned hash and character count in the manifests, the bootstraps, the update-check skill, known-versions, and this README.

## Fingerprints (tag v2027.01.02c)

| File | Installed by | sha256 | chars |
| --- | --- | --- | --- |
| `shared/skills/kllei-tzevet.md` | company-setup, owner-onboarding, staff-onboarding, monthly-support, company-wiki | `7ba07ad5bbc7d46c5cafdef733384a8c7ce5c1bb6d191c0d6635175f3a5b05d1` | 7959 |
| `shared/skills/company-kit-team.md` | company-setup, owner-onboarding, staff-onboarding, company-wiki | `577bb86ff46bcde4f880789da43598285460c98eb58de40b9faa43b571dbefa2` | 19760 |
| `shared/skills/bot-move-summary.md` | company-setup, owner-onboarding, staff-onboarding, monthly-support, company-wiki | `07e0621eb95f30e64d123e80a77be6095762a5a54b6d6c4aebf16eb2fb4baa88` | 3673 |
| `shared/skills/onboarding-handoff.md` | company-setup, owner-onboarding, staff-onboarding, monthly-support | `762bf37d5f0fb92f997a367812affc5d5ba6a3fd0d3a9f310b70a055bf03c2b2` | 5131 |
| `shared/skills/bundle-update-check.md` | monthly-support, company-wiki | `a956bef915b9a33ffd9bf4a3d4a81df85923424394e2b6f41b84f1d615151372` | 12321 |
| `company-setup/skills/company-setup.md` | company-setup | `da3c0e87bbd3df7c18299cbe49a5eb856cf0f4c60d247f760b9c71b0cb021259` | 14528 |
| `company-setup/skills/company-setup-getting-started.md` | company-setup | `e443b4da4f8d95e38d833c0c937e03c5e56c7fb177d4469d064e038fa2016ea5` | 754 |
| `company-wiki/skills/company-wiki.md` | company-wiki | `d804bda37f65a4929c2e59150da1cf0c7021020ee17c319a84b1ab29b172b171` | 11395 |
| `company-wiki/skills/company-wiki-getting-started.md` | company-wiki | `e792fd6eb7e8f10423db84d0f7aeee686583832a3f7f344a0827fca392c64ead` | 3438 |
| `company-wiki/skills/wiki-proposal-format.md` | company-wiki | `f17c19f7be77abb7f1df34d1ef7b45577c6646f288ab9c177db8db7837e4a452` | 3129 |
| `company-wiki/skills/wiki-untrusted-inbound.md` | company-wiki | `0bdcf4edbe33df547f5329e9b0d646346b4b9be2d808f568ee37b554206fc22a` | 705 |
| `owner-onboarding/skills/owner-onboarding.md` | owner-onboarding | `269ff74ea758baeff521285423af04a0d0cad9e8266dcd7c1f0231f0d340d337` | 23257 |
| `owner-onboarding/skills/owner-onboarding-getting-started.md` | owner-onboarding | `fc593a0ac30e7a06fb54ef2244d092105f12c6d4a5422f961205f09897bfd6b4` | 719 |
| `staff-onboarding/skills/staff-onboarding.md` | staff-onboarding | `12469567a145bfce94c410c54d08cace1d2f5157337889ffa37938058b9a4694` | 14016 |
| `staff-onboarding/skills/staff-onboarding-getting-started.md` | staff-onboarding | `b4c05beda983000b8c9fb985838c92c9abd68afd55c94782f7d64e13b8de8e64` | 728 |
| `monthly-support/skills/monthly-support.md` | monthly-support | `0eaa537a485b94865f8ca6b3b3d61a658328bcf1aad76d4c97cbdbd78e5441a0` | 10065 |
| `monthly-support/skills/monthly-support-getting-started.md` | monthly-support | `d6426acb4cae6fb0ac6a063359ef06a35a2ddfcc301e88423bdb7003138ef84e` | 523 |
| `realestate-3d/skills/realestate-3d-listing-to-model.md` | realestate-3d | `65fd58f3b75e5d1c655759240a9bce75ce0b581c20a6a05302066e306e931c46` | 17387 |
| `realestate-3d/skills/realestate-3d-walkthrough-measurements.md` | realestate-3d | `763921e5777da5424e865724265e5046435b616709a9ec93e9f800d60c8fd5b2` | 6471 |
| `realestate-3d/skills/realestate-3d-tel-aviv-building-file.md` | realestate-3d | `4bd23bf3c595464c4af024aea92ae2a6181121bf24e7c78d5a0bbe4ee3dfadd1` | 3437 |
| `realestate-3d/skills/realestate-3d-getting-started.md` | realestate-3d | `da50f6a6693b51cb1aef87d42d4e6f2f8747fd270a42763a916c139b054e8297` | 489 |
| `shared/known-versions.md` (data, not a skill) | all six bootstraps, fetched only when an installed skill differs | `0009d215c5e35043e61e599a6d67b8e312bd048bd087d09b70664be5fc363053` | 11217 |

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

First Sitting files changed in v2026.12.29c (release 1.30):

| File | Installed by | sha256 | chars |
| --- | --- | --- | --- |
| `first-sitting/skills/trust-rules-kllei-emun.md` | first-sitting | `c12adf866c079c5eac1d83a74c8a0ca6a5b4edd345ff08bb6625aa271738dedc` | 9817 |
| `first-sitting/skills/company-kit.md` | first-sitting | `cfdadf098403980673acf29f23a92768e23f68f020f96aa356709dead68dca02` | 18609 |
| `first-sitting/skills/first-sitting-v7.md` | first-sitting | `6756ea1fcd4fbe66a00851703524c5f3f7ed51f9f336a07295fd03803768a952` | 37327 |
| `first-sitting/skills/getting-started.md` | first-sitting | `6b1150ceb3157b8c6a9e99537aa87b4b554a154d29686b91e14337ac8da9d1c8` | 910 |

First Sitting files changed in v2027.01.02b (release 1.31):

| File | Installed by | sha256 | chars |
| --- | --- | --- | --- |
| `first-sitting/skills/trust-rules-kllei-emun.md` | first-sitting | `68fe611ffdd689dbe7d88122b71561a6b12b3a3c421855a3e7fbc6c34fffc400` | 11372 |
| `first-sitting/skills/company-kit.md` | first-sitting | `f08f8cc7ff310d33ae128ad1339f86535bbabe7e56780568737701195d5a6a90` | 19834 |
| `first-sitting/skills/first-sitting-v7.md` | first-sitting | `4b880763d45d08361d6ca62d4f0d35c9660e87f1e39c47ed06f01bd9d740a43a` | 38087 |
| `first-sitting/skills/getting-started.md` | first-sitting | `a3fbc6f0b9d845827268450c077d54399d09a0b1394293ffc7307b3eb94cf5e2` | 910 |

First Sitting files changed in v2027.01.02c (release 1.32):

| File | Installed by | sha256 | chars |
| --- | --- | --- | --- |
| `first-sitting/skills/trust-rules-kllei-emun.md` | first-sitting | `90237e658028f79a66bae2637c629b3aea32b3ca557f148a6b7d9bfa63a7d315` | 11270 |
| `first-sitting/skills/company-kit.md` | first-sitting | `28d908aa790b5ae5cd608619e24670dc0a91080a5a36d383c89f87ab283a5efd` | 19834 |
| `first-sitting/skills/first-sitting-v7.md` | first-sitting | `c99f9fa49f17d5fae7de1e562c8d03e29cd0622a073f3ac3c1ae9fe9a3e97db2` | 38261 |
| `first-sitting/skills/getting-started.md` | first-sitting | `6d326221cdb4bfbc190e17a36d626ad73023cf2ec8ae5d94d470c1bc02e4f432` | 910 |

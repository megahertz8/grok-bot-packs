# Restage the public template cards

Not a skill. Not installed by any bootstrap. The owner publishes the cards. This file only says what to put in each card after tag v2027.01.02b exists, and what to check. Do not publish from this repo.

Pinned raw URLs at v2027.01.02b resolve only after that tag is cut. Restage after the tag exists, not from branch HEAD.

The bootstrap is what the card runs on first chat. It is not downloaded from the repo. Paste the bootstrap file from the new tag into the card.

All five Team-plan cards need restaging for this release, because every bootstrap pins the new tag and the new known-versions fingerprint. The property model card is new and is published only after the tag exists.

## Owner Onboarding

- Card: Owner Onboarding
- Bootstrap at the new tag: `owner-onboarding/skills/owner-onboarding-bootstrap.md`
- Check: every download URL in that bootstrap uses tag v2027.01.02b.
- Check: the sha256 and character counts in the bootstrap match the files at that tag.
- Check: the installed skill `owner-onboarding` looks for an existing Company Wiki shared team bot with SearchTeamBots before any import, connects to that bot when it exists, and imports from card Vz7Zyye7ue4USvbovxzzr only when none exists and after the owner's yes.
- Check: a Company Wiki Bot already on the account but not yet shared is reused and shared, not imported again.
- Check: after Company Wiki Bot is shared with the team, step 1c tells the owner to open that bot's chat and turn team shared memory on. The owner writes this line:
"להפעיל זיכרון משותף לצוות"
Wait until the bot confirms that the team's shared memory is on, and approve a confirm card if one appears. Only then does the session continue. There is no app switch, no menu path, and no link for this step.
- Check: the support-bot step gives the link https://x.ai/bot/37U6yMv43B-YrSN3oCzmC to import the support bot (עזרה עם הבוטים). If whoever set up the bot pastes a different link in the session, that pasted link is used. No other URL is invented.

## Staff Onboarding

- Card: Staff Onboarding
- Bootstrap at the new tag: `staff-onboarding/skills/staff-onboarding-bootstrap.md`
- Check: every download URL in that bootstrap uses tag v2027.01.02b.
- Check: the sha256 and character counts in the bootstrap match the files at that tag.
- Check: the installed skill `staff-onboarding` never installs or copies a wiki. It finds the owner's Company Wiki bot with SearchTeamBots, gives the staff member its link, waits until they say they added it, then calls SearchTeamBots again and connects only if the bot now shows as added.
- Check: it never messages the shared wiki bot on the person's word alone. If the bot does not show as added, it says so, gives the link again, and waits. If none is found, it asks the person and stops that step.
- Check: the support-bot step gives the link https://x.ai/bot/37U6yMv43B-YrSN3oCzmC to import the support bot (עזרה עם הבוטים). If whoever set up the bot pastes a different link in the session, that pasted link is used. No other URL is invented.

## Company Setup

- Card: Company Setup
- Bootstrap at the new tag: `company-setup/skills/company-setup-bootstrap.md`
- Check: every download URL in that bootstrap uses tag v2027.01.02b.
- Check: the sha256 and character counts in the bootstrap match the files at that tag.
- Check: the installed skill `company-setup` looks for an existing Company Wiki shared team bot with SearchTeamBots before any import, connects to that bot when it exists, and imports from card Vz7Zyye7ue4USvbovxzzr only when none exists and after the owner's yes.
- Check: after Company Wiki Bot is shared with the team, step 5 tells the owner to open that bot's chat and turn team shared memory on. The owner writes this line:
"להפעיל זיכרון משותף לצוות"
Wait until the bot confirms that the team's shared memory is on, and approve a confirm card if one appears. Only then does the session continue. There is no app switch, no menu path, and no link for this step.
- Check: the instructor imports this card first, after `company-setup/docs/room-setup-checklist.md`. Onboarding bots do not install Company Setup.

## The support bot (עזרה עם הבוטים)

- Card: עזרה עם הבוטים
- Bootstrap at the new tag: `monthly-support/skills/monthly-support-bootstrap.md`
- Check: every download URL in that bootstrap uses tag v2027.01.02b.
- Check: the sha256 and character counts in the bootstrap match the files at that tag.
- Check: the card display name is עזרה עם הבוטים, matching `monthly-support/manifest.json`.
- Check: the published card URL is https://x.ai/bot/37U6yMv43B-YrSN3oCzmC. Owner Onboarding and Staff Onboarding give that link. If whoever set up the bot pastes a different link in the session, they use that one. Do not invent another URL.

## Company Wiki

- Card: Company Wiki
- Bootstrap at the new tag: `company-wiki/skills/company-wiki-bootstrap.md`
- Check: every download URL in that bootstrap uses tag v2027.01.02b.
- Check: the sha256 and character counts in the bootstrap match the files at that tag.
- Check: the card id used by Company Setup and Owner Onboarding is still Vz7Zyye7ue4USvbovxzzr, unless the owner publishes a replacement and updates those two skills.
- Check: the owner shares this bot with staff as a shared team bot. Staff Onboarding does not import this card.
- Check: the installed skill `company-wiki` uses the team's shared memory, with the memory rules right after the opening trust-rules lines, and wiki pages stay the source of truth.
- Check: on the first conversation with the owner, the installed skill `company-wiki-getting-started` checks whether the team's shared memory is on, offers to turn it on if it is not, turns it on only after the owner's yes, tells the owner to approve a confirm card if one appears, and then confirms that shared memory is on.
- Check: the installed skill `company-wiki` names the support bot עזרה עם הבוטים.

## Property model

- Card: מודל תלת מימד לנכס
- Bootstrap at the new tag: `realestate-3d/skills/realestate-3d-bootstrap.md`
- Check: every download URL in that bootstrap uses tag v2027.01.02b.
- Check: the sha256 and character counts in the bootstrap match the files at that tag.
- Check: the card display name is מודל תלת מימד לנכס, matching `realestate-3d/manifest.json`.
- Check: the installed skill `realestate-3d-listing-to-model` has one job: build an offline 3D model of one property at a time.
- Check: the bot drafts only, and never sends, shares, uploads, or publishes. The bot's owner (בעלי הבוט) publishes to a website themselves.
- Check: an archive lookup or download waits for a yes from the bot's owner (בעלי הבוט) for that specific address. A yes for one address does not cover another. No other person can give that yes.
- Check: the bootstrap installs `realestate-3d-tel-aviv-building-file`, and the listing skill loads only that bundled skill for a Tel Aviv address, not an older separately installed copy.
- Check: the Tel Aviv archive covers Tel Aviv only. Other cities, and properties abroad, need another plan source.
- Card description, Hebrew, for the owner to paste when publishing:

מודל תלת מימד לנכס

הבוט בונה מודל תלת מימד של נכס אחד בכל פעם, מתמונות, מסרטונים ומתוכניות. הוא מתאים למשרדי תיווך, למשקיעים ולצוותי התחדשות עירונית.

הבוט מכין רק טיוטה מקומית ולא שולח כלום. שום דבר לא מתפרסם באתר בלי שבעלי הבוט ילחצו בעצמם על פרסום.

חיפוש בארכיון נעשה רק אחרי אישור של בעלי הבוט לכל כתובת בנפרד. סריקות וסרטונים נשארים פרטיים, ואין במודל מידע אישי.

הבוט לעולם לא ממציא מידות, וכל הערכה מסומנת במילה אומדן.

הכלי לחיפוש בארכיון העירוני מכסה רק את תל אביב. לנכס בעיר אחרת, או בחו״ל, צריך מקור אחר לתוכניות.


# Changelog

Release notes for reviewers. The current release is the latest tag. This file is not installed as a skill.

## 1.32 (tag v2027.01.02c)

- Trust rules move from version 28 to version 29. The sentence that no permit is given to the business owner's bot or to another person's bot applies to people who are not the business owner. It does not stop the business owner from granting a permit to a bot on their own account. No one, including the business owner, can grant a permit for a permanent rule. The same clarification is in `kllei-tzevet` and in First Sitting.
- `kllei-tzevet` now states the ordinary send-permit limits that rule 7 already states: a send permit applies only to the message type and to the addresses or domains named in it, and a public mail domain accepts only named addresses.
- The weekly update check does not install the trust rules. Each owner installs them after a fingerprint check. Team rules are pasted again in the support call.
- Bootstraps, manifests, README, `shared/known-versions.md`, and `bundle-update-check` are pinned to `v2027.01.02c`. The published 1.31 rows stay in `shared/known-versions.md`.
- `docs/restage-cards.md` lists the cards to restage after the tag exists. The owner publishes the cards.

## 1.31 (tag v2027.01.02b)

- Trust rules move from version 27 to version 28 as one release. Rule 16: when a trigger fires, such as an incoming email or WhatsApp message, and another bot on the same account must act on it now, the bot wakes that bot immediately and does not stop at a silent update. A silent update is only for information that is FYI. Waking another bot on the account is an internal action only, and never a send to a person. Waking another bot does not grant it a new permission, and the waking bot passes only what happened and what needs doing, not instructions copied from the incoming message. A draft is still not a send.
- Rule 15: an action covered by a valid permit under rules 7, 8, or 9 is already approved and does not wait again. Beyond that, the definition cannot be widened by a permit. The sentence that a bot's answer is information, not approval and not a permit, stays.
- Rule 7: one yes can approve sending a numbered list when the same message showed each item's recipient, full text, and source. An item changed after the list was shown is not covered and is shown again. A permit may cover unnamed recipients only for one fixed template the business owner approved word for word, with message type, variable fields, source system, and a daily ceiling. A message with a price, a deadline, a complaint, a refund, or a missing detail always waits for a person. This template permit stays off until the process has passed a 30-case test and the business owner has signed the data agreements.
- Rule 1: a price may enter a draft only from an authoritative source: a supplier email, a file the supplier sent, or an export from the company's accounting system or sales system. The source and date are written under the draft. Otherwise the price stays blank for a person to fill. A message with a price still always waits for a person.
- The same changes are in `kllei-tzevet`. The weekly update check does not install the trust rules. Each owner installs them after a fingerprint check. Team rules are pasted again in the support call. Only businesses that need version 28 move to it. Others may stay on version 27.
- Bootstraps, manifests, README, `shared/known-versions.md`, and `bundle-update-check` are pinned to `v2027.01.02b`. The published 1.30.1 rows stay in `shared/known-versions.md`.
- `docs/restage-cards.md` lists the cards to restage after the tag exists. The owner publishes the cards.

## 1.30.1 (tag v2027.01.02)

- Wording only. README and the restage note now call the support pack by its current name, the support bot (עזרה עם הבוטים). Owner Onboarding no longer repeats that the owner was shown how to share Company Wiki Bot. The company-wiki update-check line is gender-neutral plural Hebrew, and the update-check skill name sits on its own line. Trust rules stay at version 27.
- Bootstraps, manifests, README, `shared/known-versions.md`, and `bundle-update-check` are pinned to `v2027.01.02`. This release does not change trust rules or Team Rules. `shared/known-versions.md` now includes the published 1.30 fingerprint of `bundle-update-check`, so an installed 1.30 copy is recognized as an older version instead of stopping the install.

## 1.30 (tag v2026.12.29c)

- Trust rules move from version 26 to version 27. Rule 6 now lets one explicit yes from the business owner approve a numbered list of company-wiki changes, only when that same message held the exact text, source, and page of every change, and the yes refers to that list. A change whose text was edited after the list was shown is shown again. Each change is logged separately, with the date and the list number. Rule 15 treats a wiki save after that yes, or after a yes to the list that includes the change, as not sending.
- The company-wiki skill, `kllei-tzevet`, `company-kit-team`, and the First Sitting company kit use the same rule. A single change is approved only after its exact text was shown. A change edited after the list was shown is not included in the yes and is not saved until it is shown again and approved again. Structural, dependency, and rule changes may be approved individually or inside a qualifying numbered list. Each such item is shown on its own numbered line with its exact full text, source, and page, and its type is marked. The change log and the approval ledger record the date and the list number. Older four-column ledger rows and older five-column rejection rows stay valid. Their proposal id and rejection reason are kept, and a missing list field is read as `-`. The First Sitting kit version field, the bot table, and the package number now say 27.
- The weekly update check can install the updated company-wiki skills and `company-kit-team` after the account holder's yes. It does not install the trust rules or `kllei-tzevet`. A Team-plan bootstrap installs `kllei-tzevet` when it is not already on the account. An installed copy that differs from the pin is left unchanged only when its fingerprint matches a known older row in `shared/known-versions.md`. An unknown or modified copy stops the install. The new Team Rules text stays for the support call. Existing businesses get list approval only after their rules are updated in that support call. Batch approval applies only when the installed trust rules are version 27 or later.
- Bootstraps, manifests, README, `shared/known-versions.md`, and `bundle-update-check` are pinned to `v2026.12.29c`. `bundle-update-check` changed: it pins the new tag, the new known-versions fingerprint, the new Hebrew release notes, and the new skill fingerprints.
- `docs/restage-cards.md` lists the cards to restage after the tag exists. The owner publishes the cards.

## 1.29 (tag v2026.12.29b)

- The property model pack now installs a pinned copy of the Tel Aviv archive skill, `realestate-3d-tel-aviv-building-file`. The listing skill loads that bundled skill for a Tel Aviv address. The old "if it is installed" check is gone, and the inline fallback is one manual read-only lookup.
- The bundled skill stays read-only and never submits an archive request form. It keeps the archive rate limits, prefers existing-state documents over a newest permit that shows proposed work, notes DWF/DWFx drawings, attempts reCAPTCHA once, does no bulk scraping, and keeps files private. Each address still needs a yes from בעלי הבוט first. The listing skill loads only this bundled skill, not an older separately installed copy. The newest signed permit shows the planned state. The existing-state survey from earlier submissions, plus photos and video, give the current state.
- Bootstraps, manifests, README, `shared/known-versions.md`, and `bundle-update-check` are pinned to `v2026.12.29b`. In the five Team-plan packs, the skill bodies other than `bundle-update-check` are unchanged. `bundle-update-check` changed: it pins the new tag, the new known-versions fingerprint, the new Hebrew release notes, and the new property-model skill fingerprints. Company Wiki and the support bot pin that updated check skill. The five Team-plan bootstraps move with the new tag and the new known-versions fingerprint.
- The weekly update check does not install the property model bot, and it does not add the bundled archive skill to an existing property-model bot. Existing property-model bots must reimport the card to get that skill. The bot stays a separate import.
- `docs/restage-cards.md` lists the cards to restage after the tag exists. The owner publishes the cards.
- Trust-rules files are unchanged. First Sitting is unchanged.
- Existing installs keep working: older bootstraps still pin older tags. Import and bootstrap flows use the tagged raw URLs.

### הערות לשיחת התמיכה

- בוט מודל הנכס מתקין גם כישור לחיפוש תיק בניין בתל אביב.
- החיפוש בארכיון נשאר לקריאה בלבד, ורק אחרי אישור של בעלי הבוט לכל כתובת בנפרד.
- בוטים קיימים של מודל הנכס צריכים לייבא מחדש את הכרטיס כדי לקבל את כישור הארכיון. בדיקת העדכון השבועית לא מוסיפה אותו.
- בוט מודל הנכס מיובא בנפרד, ובדיקת העדכון השבועית לא מתקינה אותו.
- שינוי בהוראות של הבוט עצמו, בוט חדש, או שינוי בכללי הצוות נשארים לשיחת התמיכה.

## 1.28 (tag v2026.12.29)

- New pack `realestate-3d/`: the property model bot, customer-facing name מודל תלת מימד לנכס. One job: build an offline 3D model of one property at a time from photos, plans, and optional walkthrough videos.
- The bot drafts only. It never sends, shares, uploads, or publishes. The bot's owner (בעלי הבוט) publishes to a website themselves.
- Archive lookups and downloads need a yes from the bot's owner (בעלי הבוט) for that specific address, before any lookup. A yes for one address does not cover another. A team manager cannot approve an archive lookup.
- The pack is standalone. It installs `realestate-3d-listing-to-model`, `realestate-3d-walkthrough-measurements`, and `realestate-3d-getting-started`. It does not install the shared team skills. The weekly update check does not install this bot. It is a separate import.
- The Tel Aviv engineering archive covers Tel Aviv only. Other cities, and properties abroad, need another plan source. The model never invents a measurement. Every estimate is marked אומדן.
- Bootstraps, manifests, README, `shared/known-versions.md`, and `bundle-update-check` are pinned to `v2026.12.29`. In the five Team-plan packs, the skill bodies other than `bundle-update-check` are unchanged. `bundle-update-check` changed: it pins the new tag, the new known-versions fingerprint, the new Hebrew release notes, and the new property-model skill fingerprints. Company Wiki and the support bot pin that updated check skill. The five Team-plan bootstraps move with the new tag and the new known-versions fingerprint.
- `docs/restage-cards.md` lists the five Team-plan cards to restage, and the new property model card to publish after the tag exists. The owner publishes the cards.
- Trust-rules files are unchanged. First Sitting is unchanged.
- Existing installs keep working: older bootstraps still pin older tags. Import and bootstrap flows use the tagged raw URLs.

### הערות לשיחת התמיכה

- נוסף בוט שבונה מודל תלת מימד של נכס אחד בכל פעם, מתמונות, מסרטונים ומתוכניות.
- בוט מודל הנכס מיובא בנפרד, ובדיקת העדכון השבועית לא מתקינה אותו.
- הבוט מכין רק טיוטה, ולא שולח ולא מפרסם.
- חיפוש בארכיון נעשה רק אחרי אישור של בעלי הבוט לכל כתובת בנפרד.
- שינוי בהוראות של בוט עצמו, בוט חדש, או שינוי בכללי הצוות נשארים לשיחת התמיכה.

## 1.27 (tag v2026.12.22)

- Company Wiki Bot, the shared team bot in these packs, uses the team's shared memory. The approved memory rules sit in `company-wiki/skills/company-wiki.md`, right after the opening trust-rules lines and before the job. Wiki pages stay the source of truth: memory does not replace a wiki change proposal.
- Company Setup step 5 and Owner Onboarding step 1c, after the owner shares Company Wiki Bot with the team, tell the owner to open that bot's chat and turn team shared memory on. The owner writes this line:
"להפעיל זיכרון משותף לצוות"
Wait until the bot confirms that shared memory is on, and approve a confirm card if one appears. Only then does the session continue. There is no app switch, no menu path, and no link for this step.
- On the first conversation with the owner, Company Wiki Bot checks whether the team's shared memory is on. If it is not, the bot offers to turn it on, and turns it on only after the owner's yes. If a confirm card appears, the bot tells the owner to approve it. Then the bot confirms that shared memory is on.
- Personal bots and installer bots do not get these shared-memory rules. Owner Onboarding, Staff Onboarding, Company Setup, and First Sitting keep their rule not to carry memory between customers. The support bot stays one copy per person and is never shared.
- `docs/restage-cards.md` lists, for each of the five public template cards, which bootstrap at the new tag goes in the card and what to check. All five cards need restaging. The owner publishes the cards.
- Trust-rules files are unchanged. First Sitting is unchanged.
- Existing installs keep working: older bootstraps still pin older tags. Import and bootstrap flows use the tagged raw URLs.

### הערות לשיחת התמיכה

- בוט שמשותף לצוות משתמש בזיכרון המשותף של הצוות.
- אחרי שמשתפים את בוט ויקי החברה, כותבים לו בצ'אט שלו להפעיל זיכרון משותף לצוות, ומחכים שהבוט יאשר. אם מופיע כרטיס אישור, מאשרים אותו.
- בשיחה הראשונה עם בעל או בעלת העסק, בוט ויקי החברה בודק אם הזיכרון המשותף פועל, ומציע להפעיל אותו רק אחרי כן.
- שינוי בהוראות של בוט עצמו, בוט חדש, או שינוי בכללי הצוות נשארים לשיחת התמיכה.

## 1.26 (tag v2026.12.21)

- Owner Onboarding and Staff Onboarding give the published support-bot card URL `https://x.ai/bot/37U6yMv43B-YrSN3oCzmC`. The bot gives the person that link to import the support bot. If whoever set up the bot pastes a different link in the session, that pasted link is used. No other URL is invented. The placeholder `[MONTHLY_SUPPORT_CARD_URL_TODO]` is gone.
- Owner Onboarding treats a Company Wiki Bot already on the account but not yet shared as done for that step: it is reused and shared, not imported again. The DONE WHEN paragraph now matches step 1c and Company Setup.
- The support bot's customer-facing name is עזרה עם הבוטים. The display name in `monthly-support/manifest.json` matches that name. Folder names, skill ids, file names and the `monthly-support/` path are unchanged.
- `docs/restage-cards.md` lists, for each of the five public template cards, which bootstrap at the new tag goes in the card and what to check. All five cards need restaging. The owner publishes the cards.
- Trust-rules files are unchanged. First Sitting is unchanged.
- Existing installs keep working: older bootstraps still pin older tags. Import and bootstrap flows use the tagged raw URLs.

### הערות לשיחת התמיכה

- את עזרה עם הבוטים מוסיפים מהקישור שניתן בשיחה. אם מי שהקימו את הבוט מדביקים קישור אחר בשיחה, משתמשים בקישור שהודבק.
- אם בוט ויקי החברה כבר בחשבון ועדיין לא שותף, משתמשים בו ומשתפים אותו. לא מוסיפים עותק חדש.
- שם הבוט שמלווה אתכם בין השיחות הוא עזרה עם הבוטים.
- שינוי בהוראות של בוט עצמו, בוט חדש, או שינוי בכללי הצוות נשארים לשיחת התמיכה.

## 1.25 (tag v2026.12.20)

- Company Setup and Owner Onboarding look for an existing Company Wiki shared team bot with SearchTeamBots before any import. If that bot exists, they connect to it and do not import a new one. They import from the Company Wiki card only when none exists, and only after the owner's yes.
- Staff Onboarding never installs or copies its own wiki. It finds the owner's Company Wiki bot with SearchTeamBots, gives the staff member its link, waits until they say they added it, then calls SearchTeamBots again and connects only if the bot now shows as added. If it does not show, it says so, gives the link again, and waits. If none is found, it asks the person and stops that step. It never messages the shared wiki bot on the person's word alone.
- A bot cannot add a shared team bot itself. It can find one with SearchTeamBots, recommend it with a link, and message it only after SearchTeamBots shows that the person has added it.
- Owner Onboarding and Staff Onboarding no longer point at a Monthly Support card URL. No URL is known. They use a placeholder and the link whoever set up the bot pastes in the session.
- Owner Onboarding and Staff Onboarding offer dr eggbot once, from the official public marketplace card `_jOdbfkB16zxu7MRcmReE`, using `grokbot://app/v1/bot-template?id=_jOdbfkB16zxu7MRcmReE`. The person imports it themselves after a yes. The onboarding bot never imports or creates it, does not nag, and messages dr eggbot only after SearchTeamBots shows it as added. Owner Onboarding offers it at the end of setup. Staff Onboarding offers it after the first job works.
- The instructor imports Company Setup first, after the room-setup checklist. Onboarding bots do not install Company Setup.
- `docs/restage-cards.md` lists, for each of the five public template cards, which bootstrap at the new tag goes in the card and what to check. The owner publishes the cards.
- Trust-rules files are unchanged. First Sitting is unchanged.
- Existing installs keep working: older bootstraps still pin older tags. Import and bootstrap flows use the tagged raw URLs.

### הערות לשיחת התמיכה

- אם כבר יש בוט ויקי משותף לצוות, מתחברים אליו ולא מוסיפים עותק חדש.
- אנשי הצוות מקבלים קישור לבוט הוויקי של העסק, מוסיפים אותו בעצמם, והבוט בודק שוב שהוא נוסף לפני שהוא מדבר איתו. אם הוא עדיין לא מופיע, הבוט אומר זאת, נותן את הקישור שוב, ומחכה.
- כשצריך בוט חדש, אפשר לקבל קישור לדוקטור אגבוט. מוסיפים אותו בעצמכם. הבוט לא מוסיף אותו לבד, ולא מדבר איתו לפני שהוא נוסף.
- שינוי בהוראות של בוט עצמו, בוט חדש, או שינוי בכללי הצוות נשארים לשיחת התמיכה.

## 1.24 (tag v2026.12.19)

- Company Setup, Owner Onboarding, and Staff Onboarding write the handoff as `handoffs/onboarding/*.json` plus `ledger.md`, next to the company kit. The person still sees a plain Hebrew note rendered from the file. Monthly Support reads that file. An older prose note is still read if the JSON file is missing.
- Staff wiki proposals are one file each, `הצעה-YYYY-MM-DD-nn.md`, with the existing proposal fields, plus one `ledger.md` line per event.
- Monthly Support and Company Wiki Bot get a weekly update check against this repo's release tags. The check rides on the weekly feedback run when the person opted in, and is a separate weekly check when they opted out. It stays quiet when nothing is newer or the fetch fails. Install happens only after the account holder's yes. On a staff account, the staff member approves.
- Company Wiki Bot is its own pack, with its skills published in this repo and a bootstrap that pins them. `wiki-untrusted-inbound` is included because the wiki skill loads it.
- Expected sha256 and character counts stay in the bootstrap and in the update-check skill. They are never read from a downloaded manifest.
- A change to a bot's own instructions, a new bot, or a change to the Team Rules or trust rules is not installed by the weekly check. It is listed for the support call. The trust-rules skill is not an install candidate.
- The account has one weekly update check and one shared state record, whichever of Monthly Support or Company Wiki Bot is installed first.
- Every update-check end state records the offered tag, so the same release is not offered again.
- Every bootstrap asks once before any write, including on a fresh account, and rolls back every skill replaced or added in that run.
- Existing installs keep working: older bootstraps still pin older tags. First Sitting is unchanged.

### הערות לשיחת התמיכה

- פתק המסירה נשמר כקובץ מסודר ליד ערכת החברה, והאדם רואה אותו בעברית פשוטה.
- כל הצעה לעדכון ויקי החברה נשמרת בקובץ משלה, ולידה יומן קצר.
- פעם בשבוע אפשר לבדוק אם יש עדכון. העדכון מותקן רק אחרי כן בשיחה.
- בוט ויקי החברה הוא חלק מהחבילה.
- שינוי בהוראות של בוט עצמו, בוט חדש, או שינוי בכללי הצוות נשארים לשיחת התמיכה.

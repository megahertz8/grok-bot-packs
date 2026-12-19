# Changelog

Release notes for reviewers. Tag v2026.12.19 is released. The next tag is cut only after review. This file is not installed as a skill.

## 1.25 (tag v2026.12.20, not cut yet)

- Company Setup and Owner Onboarding look for an existing Company Wiki shared team bot with SearchTeamBots before any import. If that bot exists, they connect to it and do not import a new one. They import from the Company Wiki card only when none exists, and only after the owner's yes.
- Staff Onboarding never installs or copies its own wiki. It finds the owner's Company Wiki bot with SearchTeamBots, gives the staff member its link, waits until they confirm they added it, then connects. If none is found, it asks the person and stops that step. It messages the shared wiki bot only after that bot is added.
- A bot cannot add a shared team bot itself. It can find one with SearchTeamBots, recommend it with a link, and message it only after the person has opened a chat with it.
- Monthly Support can keep per-client meeting notes and a commitments list (what was agreed, who, by when) in the customer's Notion or a local folder, created only after the customer's yes. At the start of each call it reads the last notes and open commitments. Between calls it uses those notes to answer what was agreed or what the next steps are. Anything the notes cannot answer follows the existing stuck-question mail to whoever set up this bot. An optional weekly routine drafts a reminder of open commitments and never sends it. The routine is created only after a yes. Trust rules and draft-only sending stay in place.
- Owner Onboarding and Staff Onboarding no longer point at a Monthly Support card URL. No URL is known. They use a placeholder and the link whoever set up the bot pastes in the session.
- The instructor imports Company Setup first, after the room-setup checklist. Onboarding bots do not install Company Setup.
- `docs/restage-cards.md` lists, for each of the five public template cards, which bootstrap at the new tag goes in the card and what to check. The owner publishes the cards.
- Trust-rules files are unchanged. First Sitting is unchanged.
- Existing installs keep working: older bootstraps still pin older tags. The pinned raw URLs at v2026.12.20 will resolve only after that tag is cut.

### הערות לשיחת התמיכה

- אם כבר יש בוט ויקי משותף לצוות, מתחברים אליו ולא מוסיפים עותק חדש.
- אנשי הצוות מקבלים קישור לבוט הוויקי של העסק, מוסיפים אותו בעצמם, ורק אחר כך הבוט מדבר איתו.
- בשיחות התמיכה אפשר לשמור רשימות והתחייבויות, רק אחרי כן. בין השיחות אפשר לשאול מה סוכם ומה הצעד הבא, לפי הרשימות האלה. תזכורת שבועית, אם מבקשים אותה, נשארת טיוטה.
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

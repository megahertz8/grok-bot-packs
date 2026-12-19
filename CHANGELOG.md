# Changelog

Release notes for reviewers. This file is not installed as a skill.

## 1.25 (tag v2026.12.20)

- If a Company Wiki Bot already exists as a shared team bot, Company Setup and Owner Onboarding do not import the card. They connect to that shared bot with SearchTeamBots. The card import stays for a fresh company with no wiki yet. Owner Onboarding still shows the owner how to share the wiki with staff.
- Staff Onboarding never installs, imports, or copies its own wiki. It finds the owner's Company Wiki Bot with SearchTeamBots, gives the staff member the link, waits until that bot shows as added, then connects. It messages that bot only after it is added. Otherwise it asks the person.
- Monthly Support keeps meeting notes and commitments between calls with the same person. They live in the person's Notion, or in a local folder the person names, never in this repo. Creating a page, database, or folder waits for a yes. At the end of a call the note and the new commitments are shown, and saved only after a yes. The next call reads the last notes and the open commitments first. A weekly routine, created only after a yes, drafts a reminder for the person to read. Nothing is sent.
- Owner Onboarding and Staff Onboarding use the placeholder `[MONTHLY_SUPPORT_CARD_FROM_THIS_RELEASE]` for the Monthly Support card. The link must be the card published from this release. This repo has no share id for that card.
- The instructor imports Company Setup first. Owner Onboarding and Staff Onboarding do not install it.
- Existing installs keep working: older bootstraps still pin older tags. First Sitting is unchanged. The trust-rules skill is unchanged.

### הערות לשיחת התמיכה

- אם כבר יש בוט ויקי חברה משותף לצוות, מתחברים אליו ולא מייבאים עותק נוסף.
- אנשי צוות לא מתקינים עותק משלהם של בוט ויקי החברה. פותחים את הקישור של הבוט המשותף, ומחכים עד שהוא נוסף.
- בין שיחות התמיכה נשמרים פתקים והתחייבויות, רק אחרי כן, אצלכם. תזכורת שבועית מנוסחת לקריאה, ולא נשלחת.
- קישור כרטיס הליווי החודשי הוא הכרטיס שפורסם מהגרסה הזו.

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

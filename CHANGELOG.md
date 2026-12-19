# Changelog

Release notes for reviewers. The tag is cut only after review. This file is not installed as a skill.

## 1.24 (tag v2026.12.19, not cut yet)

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

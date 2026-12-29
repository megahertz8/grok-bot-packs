# Find a Tel Aviv building file (תיק בניין)

Use when the property model bot needs permits, plans or scanned building documents for a Tel Aviv-Yafo address, from the municipal engineering archive (handasa.tel-aviv.gov.il). This skill covers Tel Aviv only.

Before any lookup or download, each address needs a yes from the bot's owner (בעלי הבוט). A yes for one address does not cover another. Follow the rules in realestate-3d-listing-to-model as well.

Inputs: {street} in Hebrew, {house_number}, optional {entrance} (כניסה).

1. In the signed-in browser, open the Tel Aviv engineering archive: https://handasa.tel-aviv.gov.il (building file search, עיון בתיקי בניין).
2. Search by address (בחר/י אופן חיפוש = כתובת). Type {street} and pick the matching autocomplete suggestion with a mouse click; typing alone isn't enough. Enter {house_number} (and {entrance} if any).
3. Click חפש (Search). The results page URL looks like `/Pages/searchResultsAnonPageNew.aspx?partialAddress=<streetcode>_<number>`; note it so the address can be reopened directly next time.
4. Open פרטי תיק בניין (building file details). Note the file number (מספר תיק) and flags like listed or dangerous building.
5. List what's available (permits, plans, scans) with dates, before downloading anything.
6. Pick the few documents that answer the question, then download them slowly (see Rate limits). They stay private on the box: no upload, no publishing.
7. Report: file number, results URL, list of documents with dates, which were downloaded and their paths, and what each likely contains (area, storeys, apartments per floor, roof, walls, foundations, gush/chelka, year).

## Rate limits (the archive throttles downloads)
- After about 5 downloads in a row the site stops producing files and the viewer times out, and an immediate retry fails too. Treat that as throttling, not an outage.
- Rank the documents first and download the 1-2 most important ones first.
- Pause between downloads (about a minute) instead of downloading back to back. Keep a session to a handful of files.
- If downloads stop, don't loop. Stop, report what was saved and what is still missing, and retry the rest in a separate session later (an hour or more), again most important first.

## Which documents matter
- The newest signed permit (היתר חתום) often shows PROPOSED work (strengthening/תמ"א 38, added balconies, interior changes). For the layout as it stood before that work, look for earlier architecture submissions (תכנית מתוקנת / תכנית הבקשה להיתר), which usually include an existing-state survey (מצב קיים), the survey map (מפת מדידה להיתר), and the older signed plans (for example 1960s permits).
- Area calculations (חישוב שטחים) and טופס 1 list apartments per floor with main areas.
- Plans often mark demolition and new work in different colours or dashed lines; read the legend (מקרא).
- Architectural drawings are often Autodesk DWF/DWFx rather than PDF. DWFx is XPS-based (xpstopdf or gxps can render it); DWF 6 holds W2D streams and needs a converter. Ignore the .sgn signature files.

## Notes
- There's a reCAPTCHA; attempt it once like any captcha.
- Read only. This pack never submits archive request forms (e.g. פניה מקוונת לארכיון). If a form would be needed, stop and tell the owner.
- Respect the site's terms of use (תנאי שימוש): manual lookups for a specific home, no bulk scraping.
- Keep every downloaded file private. Do not upload or publish it.

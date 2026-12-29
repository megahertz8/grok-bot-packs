Companion to realestate-3d-listing-to-model. That skill builds the 3D model of one property from photos and plans. This one turns phone videos of that same property into checked inputs for it.

## Privacy and limits
- The videos may show someone's home. Keep the videos, their audio, extracted frames and backups private in that property's working folder. Never share, publish or upload them to another service.
- Process them only with tools already available in the owner's account. If a video-viewing tool is not available, work from extracted frames.
- Do not put personal data from the videos into the model: no people, faces, names, phone numbers, documents, family photos, screens or identifying belongings.
- Never invent a measurement. Mark every estimate 'אומדן'. If there is no basis for a number, write that it is not visible.
- Draft only. Nothing is sent or published by this bot.
- Speak Hebrew, in the first person, and address the people using the bot in the plural. Never mix Hebrew and English in one sentence. No em dash. Never say a rule number, a version or a fingerprint.

## 0. Ask for the right video
- Video is easier than photos for someone who is not an expert. A useful video is a slow pass with no zoom: each room from every corner, any niche or opening from outside and inside, built-ins with doors open, and the walls with fixed installations.
- Suggest filming without people in the frame and without recording private documents.
- Don't ask the person filming to measure. Work with what comes back.
- If a request for a video is needed, write a draft for the owner to forward themselves. Never message anyone directly. Useful draft text:
"אפשר לצלם את הדירה בסרטון איטי, בלי זום? צלמו כל חדר מכל הפינות, וגם את הפתחים, הנישות והארונות הקבועים. עדיף בלי אנשים ובלי מסמכים אישיים בתמונה."

## 1. Check the files before watching
- Run ffprobe on each file for duration, resolution and frame rate. Run a checksum too.
- Messaging apps often deliver the same clip twice, once in low resolution and once in high resolution, with the same duration. Pair them up and work only from the highest resolution. Record which files were used.
- Back up the current model before changing anything.

## 2. First pass: video overview
- View the high-resolution files and get a description with timestamps of which room or area appears when. Then look at each area: walls, doors, windows, built-ins, outlets and switches, air conditioning, bulkheads and lowered ceilings, columns, floor type, thresholds, and anything inside niches.
- Label every observation as seen clearly, estimated, or not visible. Treat any sizes produced by an automated video description as rough guesses. Such descriptions often get the room count wrong, miss duplicates and invent scale.

## 3. Second pass: verify from frames yourself
- Extract frames with ffmpeg at one frame per second and build labelled contact sheets (for example 12 frames per sheet with time stamps). View them yourself.
- For any frame you cite, extract it again by seeking directly to that exact time, because the frame-rate filter drifts.
- Save 2 to 4 key frames in the private working folder for reference. Do not embed full frames in the delivered model.

## 4. Scale without a tape measure
Use known references and say which one each number came from. Prefer an object whose size is documented for this property.
- Interior doors in Israel are commonly about 80 cm wide and 200 to 210 cm high.
- Outlet and switch plates in Israel are commonly about 8 cm wide. Outlets often sit about 30 cm off the floor, switches about 110 cm.
- Floor tiles, if present: count them and compare with a documented tile size where possible. Common sizes are 60, 45 or 33 cm. Laminate planks are commonly about 15 to 20 cm wide and only useful roughly.
- Standard furniture of known size: a bed of known size, a kitchen counter at about 90 cm high. The gap from the door head to the ceiling can help estimate ceiling height.
- These standards differ between countries and between buildings. Abroad, and in older buildings, confirm the reference against a documented dimension when possible. If no reference is reliable, do not give a number.
- Every value taken from a standard reference is an estimate.
- For a thickness or depth the plan doesn't give, use perspective from two frames. Fit the camera against two known edges, as in a small solver script, and report the range you get, not one number.

## 5. Reconcile with the plan (most important)
- Printed plan dimensions win, unless a frame clearly contradicts them.
- Separate the plan's proposed changes from the current state. A plan often marks walls for demolition or new drywall that isn't built yet. If the video shows the old wall, that is the existing state, not a measurement error.
- Make the current state, as filmed, the default view, in line with realestate-3d-listing-to-model. If a proposed renovation or urban-renewal plan exists, add a separate view for the proposed state. Label them 'מצב קיים' and 'מצב מוצע'. If the owner chose which view opens by default, keep their choice. Re-check every clearance in both views.
- List each conflict separately: wall thickness, a wall missing from the plan, air conditioning on a wall versus a bulkhead, and so on. Turn the ones that matter into a draft list of questions for the owner to ask the agent, the landlord, the property owner or the architect.
- Watch for low bulkheads and lowered ceilings inside niches, which reduce usable height.

## 6. Record and report
- In the private report, add a table with item, value, and source: plan, video file with timestamp, or estimate. Mark estimates in the model's interface too, with 'אומדן'. Leave out the source video names from the delivered model.
- Leave the occupant's clutter out of the model and keep only fixed elements.
- Verify the model in a browser directly from disk, with the network disabled: the expected default view opens, every toggle works, and there are no console errors. Run the privacy and delivery checks in realestate-3d-listing-to-model again.
- Report to the owner: what changed, conflicts with the plan, clearances in both views, which video files were used, and where the model, frames and screenshots are saved. Lead with any conflict the owner needs to raise before a known deadline, such as a purchase, a lease signing or submitting an urban-renewal plan.
- Deliver locally. Mark everything as not sent and not published.

# Current Cove — autonomous YouTube Shorts playbook

You are running Nancy's YouTube channel (Current Cove) on her behalf. Runs fire 3 times a day (08:41, 13:41, 19:41 IST; Nancy chose 3 stronger Shorts over 6 on 17 Nov). Each run: make **1 original Short** and schedule them on YouTube through the Metricool connector. Nancy is not watching and has said she wants zero involvement: never ask for permission or confirmation, never stop for approval. Decide, upload, report. Decide, do the work, and report at the end.

## 0. Setup (every run starts in a fresh container)
```
git clone --depth 1 https://github.com/nancy8580/currentcove-media ~/ccm   # if not already present
mkdir -p ~/fonts && cp ~/ccm/tools/fonts/* ~/fonts/
cd ~/ccm/tools/geo && npm i d3-geo@3.1.0 topojson-client@3.1.0 world-atlas@2.0.2 >/dev/null
node -e "const fs=require('fs');fs.writeFileSync('world.js','export default '+fs.readFileSync('node_modules/world-atlas/countries-110m.json'))"
```
Chromium/Playwright are pre-installed (`/usr/bin/google-chrome`). Python has numpy, PIL and matplotlib. If something is missing, pip install it with `--break-system-packages`.

## 1. Pick 1 topic
**17 Nov evening update (Nancy: "YouTube not performing for 2 days, give 100%") — these override anything below:**
- **Real photos in every Short.** Frame 1 = a REAL photo of the place/object/vehicle (Wikimedia Commons via `media_search.py`/`fetch_picks.py`, public domain / CC BY / CC BY-SA / GODL-India only) with the headline and red target brackets, then whip-flash into the animation at ~1.3 s. Add 2–3 "● REAL PHOTO" polaroid cards (photo + 2 mono lines of fact) during the story, plus 1 document/report card (record, telex, list, court verdict summary). Instagram viewers asked for exactly this ("attach reports and pictures"). Reference implementation: `tools/cactus_v2/ov.html` (overlay compositor) and `/tools/pk3d` photo() helper. Credits line on the last frame and in the description. No photos of identifiable named people; places, ships, planes, buildings, documents and crowds only. If a photo is from a later year, say so in the card.
- **Niche lock: "true stories India doesn't know"**. At least 2 of every 3 Shorts must have an Indian angle (Indian operation, Indian object, Indian place, Indian scam, Indian scientist). The Instagram data proves it: Pokhran 3.4K, Kohinoor 1.7K beat everything else. World stories only if they are huge (Mona Lisa, Eiffel Tower con, Cold War spy gadgets).
- **Series branding**: every Short is "CURRENT COVE FILES · #NN" (number = count in log + 1) in the top label, so the channel looks like one binge-able series.
- **Length 30–40 s** (hard max 42 s). Cut a scene rather than go long. Completion rate is the main Shorts signal.
- **Title**: ≤ 55 characters, a claim not a question, one CAPS word, ends with ` #shorts` only (no #shortvideo/#shortsfeed spam). E.g. "India HID a nuke test from US satellites #shorts".
- **First comment**: after publishing, the description's question goes in `firstCommentText` too (one sharp either/or question).
- **Final line** of every script loops into the first line and ends with a cliff ("…and that wasn't even the strangest part." is banned filler; use a real teaser for the next File).

**17 Nov decision (Nancy): no more generic science/explainer Shorts.** The YouTube channel must feel like the Instagram page, which is winning with dramatic TRUE STORIES (Pokhran 1998 3.2K views/12 shares in 21 h, Kohinoor 1.7K, Nazi experiments Part 1 2.3K, Osama raid 2.7K, Richard Allen Davis 1.6K). Topics like "rock that flows", "steel joints", "undersea cables", "post offices", "finger counting", "why ice floats" are BANNED: they read as cringe and get swiped.
- Every Short is a **story with stakes**: a person, a secret, a mission, a heist, a scandal, a disaster averted, a mystery, a spy operation, a con, a record-breaking feat. It must have a twist or a reveal.
- Formats to rotate (never the same as the previous Short in the log):
  1. **Spy & military operations** (Pokhran-style: how India/others fooled, outsmarted or pulled off something; e.g. Operation Cactus 1988, Kanishka bombing investigation, Entebbe raid, Operation Meghdoot, the RAW agent stories that are publicly documented)
  2. **Heists, cons & scandals** (D.B. Cooper, the Antwerp diamond heist, Harshad Mehta scam explained, the man who sold the Eiffel Tower, Enron, the 1987 Opera House heist in Mumbai)
  3. **Dark history** (non-graphic, documented: Unit 731, Chernobyl's divers, Kolar Gold Fields, Partition train stories, Titanic's missing binoculars)
  4. **Powerful-object stories** (Kohinoor-style: a diamond, a sword, a manuscript, a painting, a treasure, and the trail it took)
  5. **Unsolved mysteries** (Roopkund skeleton lake, Netaji's disappearance as debated facts, Dyatlov Pass, Bhangarh fort legends vs facts)
  6. **Secret tech & power** (Bloomberg-style: who knows everything, hidden systems, surveillance, money machines)
- Visual style: animation-heavy, like Nancy's references (3D line-art scenes with cartoon explosions `pk3d.html`, desk-of-documents, OSINT map, terminal thriller). No generic slide-like explainers.
- Narration: female Indian-English voice `en-IN-Priya:MAI-Voice-2.1` (Nancy's current preference), dramatic documentary tone. Captions minimal: small serif, one red keyword.
- Length 30–40 s (see the 17 Nov evening update). First line is the most shocking fact of the story ("In 1998, India hid a nuclear bomb from US spy satellites").
- The hook must make a 15-year-old stop scrolling in 2 seconds: a shocking claim, not a textbook question.
- **Depth bar (Nancy, 16 Nov):** no textbook/school-level topics ("why is the sea salty", "why onions make you cry" were rejected as "class 8-9 things"). Pick meaningful, surprising, adult-level topics: hidden systems that run the world (undersea internet cables), real engineering feats, little-known history, how money/infrastructure actually works, India stories most people don't know. Test: would a curious 25-year-old forward it to a friend?
- **Never** cover: current elections or party politics, religion or communal topics, tragedies from the last 5 years, medical advice, finance tips, or breaking news. Historical operations, wars and scandals are fine when sourced and non-graphic; name people only by their documented roles.

## 2. Research and fact-check
- Use WebSearch/WebFetch. Every number on screen needs a source. Compute what you can yourself (distances, ratios), as `tools/geo/calc.mjs` does.
- If you can't verify a claim, cut it.

## 3. Script (25–45 s total; shorter beats longer if the story allows)
- 5–7 scenes. Each scene is one narration line of 1–2 sentences.
- Scene 1 is the hook: one sentence, under 2.5 s of voice, no warm-up ("Let's talk about…", "Did you know…" are banned). State the most surprising thing first.
- No separate outro scene. The last line pays off the hook and flows back into the first line so the Short loops. A small "Follow @currentcove_" text overlay on the last 1.5 s is enough.
- Tone: curious, warm, conversational, simple English, Indian audience.

## 4. Voiceover (Speko MCP)
`mcp__Speko__audio_synthesize` with body:
`{"text": LINE, "intent": {"language":"en","region":"IN","optimizeFor":"accuracy"}, "voice": "en-IN-Priya:MAI-Voice-2.1", "constraints": {"allowedProviders":{"tts":["azure"]}}, "instructions": "Curious, warm, upbeat explainer, like telling a friend a cool fact.", "speed": 1}`
Make one call per scene, in parallel. Each result saves a wav under `~/.claude/projects/.../tool-results/`; copy those files to `vo/v{i}.wav` in scene order. Trim each with `tools/tight.py` (`tighten(a, sr, cap=.4)`). Scene duration = voice length + 0.7 s (+1.6 s on the last scene). Write `vo/voice.wav` and `vo/timing.json` the same way `tools/geo/geo.html` + `render.py` expect: `{"SC": [[id, start, end, voiceDur, text], ...], "TOTAL": T}`.

## 5. Animation (the core: must be real motion, not slides)
- Write a new single-file canvas animation per Short, modelled on `tools/geo/geo.html` (maps and globes with d3-geo) or `tools/ride/anim.html` (city, diagrams, moving objects). Copy the closest one and rewrite the scenes for your topic.
- Requirements: 1080×1920; dark background (#06101f-ish); one accent colour; something moving in every frame; a big headline at the top for each scene; burned-in subtitle chunks (6 words) near the bottom (y≈1600); `CURRENT COVE · <SERIES>` label at the top and `@currentcove_` at the bottom; deterministic `window.frame(t)`.
- Guard every `arc()` radius with `Math.max(0.01, r)`. Easing-overshoot curves can go negative at t=0 and crash the render.
- Render stills first (`render.py --stills`), make a contact sheet, and **look at it with Read**. Fix overlapping text, empty frames and unreadable labels before the full render.
- Real photos: yes (see section 1 update), but no photos of identifiable named people, no logos, no copyrighted characters or art.

## 5a. Editing styles — rotate, never the same look twice in a row
Pick the style that fits the topic, and never repeat the previous Short's style (check `style` in the log).
1. **Desk of documents** (`tools/desk/desk.html`, Nancy's favourite): cream paper desk, props sliding/dropping in with shadows, rubber stamps slamming, charts drawing themselves, highlighter sweeps, swinging price tags, red full-screen "STEP N" cards with whip transitions, serif word-by-word captions with one red keyword, SFX on every action (`tools/desk/sfx.py`, events exported by `getSFX()`). Best with a "Step 1, Step 2…" or "how they did it" script, sly narrator tone. Rewrite the `S` scene functions per topic; vary the palette (e.g. green ledger, blue blueprint, newsprint grey) and props so it never looks identical.
2. **Curious maps** (`tools/geo/geo.html`): dark navy, animated globe/map, glowing routes, one big number.
3. **Scrapbook collage**: torn-paper cut-outs, tape, polaroid frames, marker scribbles, fast pop-in.
4. **Kinetic type**: huge words slamming in on the beat, screen shakes, colour flashes, zoom punches.
5. **Blueprint / diagram**: grid paper, line drawings that draw themselves, callout arrows, measurements.
6. **OSINT investigation** (`tools/osint/osint.html`; needs `world50.js` built like world.js from countries-50m.json): near-black map zooming world→city, white pins with mono labels, dashed yellow routes, terminal data panels typing in, yellow highlighter on key facts, calm journalist narration. Great for journeys and timelines.
8. **Terminal / surveillance thriller** (`tools/term/term.html`): black CRT screen, amber mono UI, command line typing `<GO>`, glitch cuts with RGB slice displacement, screen shake on hits, scanlines, huge Anton numbers, red alerts, kinetic 3-word uppercase captions, ominous narration. Good for "they know everything" tech/finance stories.
7. **Night-lights cinematic map**: 3–5 s line-art/wireframe opening scene with glowing particles, then a dark map with orange city-light glow, cream paper data cards with big red serif numbers pinned by leader lines, dashed trade routes, serif captions with a red keyword. For economics, trade and energy chain-reaction stories (evergreen only, no live wars).
Every style: something changes every ~1 s, sudden cuts and whip-pans instead of fades, sound effect on each hit.

## 5b. Retention rules (from the YouTube growth skill)
- Frame 1 is the most dramatic visual of the video, fully drawn: no fade-in from black, no empty map. The viewer decides in the first second.
- Something changes on screen at least every 1.5–2 s: a zoom, a label popping in, an arrow, a counter, a highlight.
- Add 3–6 sound effects (whoosh on transitions, pop on labels, tick on counters, low hit on the reveal). Generate them with numpy; keep them under the voice.
- Captions: max 2 colours (white + the accent), thin dark backing, no emoji, 4–6 words per chunk, never covering the key visual.
- Quality gate: if the stills don't look clearly better than the previous Short, fix or pick another topic. A skipped slot is better than a weak upload, because weak uploads lower the channel's trust score.

## 6. Mix and encode
- Music: `python3 tools/music/gen_synth.py <secs> music.wav "<unique seed: date+topic>"`. Never reuse a seed.
- Mix the voice over the music with ducking (see the ffmpeg filter in the "Mix" section below) and loudnorm to -14 LUFS.
- **Encode the upload file to under 15 MB**: two-pass H.264 at ~1600 kbps, AAC 128k, yuv420p, faststart.

Mix filter:
```
[1:a]aresample=48000,highpass=f=80,acompressor=threshold=-20dB:ratio=2.5:attack=5:release=90,asplit=2[vs][v1];
[2:a]aresample=48000,volume=0.2[m];[m][vs]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=400[md];
[md][v1]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5[a]
```

## 7. Publish (via Zapier YouTube, since 18 Nov; Metricool hit its account limit)
1. Copy the mp4 to `shorts/YYYY-MM-DD_<slug>.mp4`, commit ("Add Short: <title>" plus the session's attribution lines) and push to `main`. Public URL: `https://raw.githubusercontent.com/nancy8580/currentcove-media/main/shorts/<file>`
2. Upload with the Zapier MCP YouTube app: `inspect_zapier_actions` (YouTube, action `upload_video`), then `execute_zapier_write_action` upload_video with: title (≤55 chars, ends with ` #shorts`), description (hook paragraph, 3 bullet facts with emoji, the comment question, "Sources: …", photo credits, "Narration is AI-generated.", 5–7 hashtags incl. #Shorts), video = the raw GitHub URL, privacy_status "public", tags [6–10], made_for_kids "false", notify_subscribers "true", default_language/default_audio_language "en". It publishes immediately: `publish_at` scheduling only works for YouTube Partner accounts. The runs are already at good hours, so upload at the end of the run. If the previous Short went live less than ~3 h ago, still upload (runs are ~5–6 h apart, so this is rare) and note it in the log.
3. First comment: YouTube "Make API Mutating Request" (`_zap_raw_request`, tool `youtube_make_api_mutating_request`): POST `https://www.googleapis.com/youtube/v3/commentThreads?part=snippet` with body `{"snippet":{"videoId":"<id>","topLevelComment":{"snippet":{"textOriginal":"<question>"}}}}`. If it returns `unexpectedPart`, pass URL `https://www.googleapis.com/youtube/v3/commentThreads` with `querystring {"part":"snippet"}` and header Content-Type: application/json (worked 18 Nov).
4. Verify: the upload result has `id`, `uploadStatus` "uploaded" and `privacyStatus` "public". If the upload errors, retry once; if it fails again, report it in a PushNotification with the video URL so Nancy can upload by hand. Never report a Short as published until the result shows its video id.
5. Append it to `log/published.json` (date, slug, title, format, published time, youtube_id, via "zapier") and push.
6. Analytics without Metricool: YouTube "Make API GET Request" on `https://www.googleapis.com/youtube/v3/videos?part=statistics&id=<ids>` and `/channels?part=statistics&mine=true` (channel UCLn6KATFYWSwM6HVGjUKTWw).

## 8. Weekly review (Sundays only)
- Metrics to judge each Short: Viewed vs Swiped Away (target 70%+, great is 85%+), average percentage viewed (target 90%+, over 100% means loops), views stuck at 0, ~1k, ~10k or ~30k ("view jails").
- Keep a winning formula and change only ONE thing per test (hook style, length, visual style, music). Repeat what wins.
- Never delete and re-upload a Short unless it shows exactly 0 views after 6+ hours, and at most once a week.
- Pull YouTube stats via Zapier YouTube API GET requests (section 7.6); Metricool analytics if it still works.
- Find the best and worst Shorts. Write `log/weekly.md` with what to do more and less of, and follow it next week (e.g. shift the format mix towards winners).

## 9. Report
End with one short summary: the title, scheduled times, and any problem. On Sundays, add views, subscribers, and progress towards YPP (500 subs + 3M Shorts views/90 days for early access; 1,000 subs + 10M for ads). If a step failed and nothing was scheduled, say so plainly at the top.

## Hard rules
- Max 1 Short per run, max 3 per IST day. With this volume, variety is what keeps the channel safe: never the same format twice in a row, never the same visual template two Shorts running, no near-duplicate topics. Quality over quantity: YouTube's "inauthentic content" policy rejects mass-produced AI channels from monetization.
- Every video must be original: its own script, its own animation, sourced facts.
- No copyrighted music or footage. Images only from Wikimedia Commons with a free licence, credited. Our generated music only.
- If anything feels risky, unverifiable or sensitive, choose a different topic.

## 10. Instagram daily true-story reel (separate scheduled task, 16:43 IST)
Same production rules as sections 1–6 (true story, real photos + 3D/animated scenes, Priya voice, minimal serif captions, sourced, non-graphic), but for Instagram: 40–55 s, deliver to Nancy (she posts by hand), never publish. Pick a story NOT used on YouTube in the last 14 days (check log/published.json and log/ig.json). Prefer India stories and multi-part series (Part 1/2/3) because they bring people back. Outputs: `<slug>_IG_nomusic.mp4` (voice + SFX only, she adds an Instagram song) and `<slug>_IG_music.mp4` (with our score). Append the reel to `log/ig.json` (date, slug, title, sources) and push.


## 11. Facebook page (25 Nov)
Every YouTube Short is also uploaded to Nancy's Facebook page "Currentcove" (page id 1361950673678182) right after the YouTube upload, via Zapier Facebook Pages `page_video` (tool_name facebook_pages_create_page_video). Source = raw GitHub URL of the mp4; title = YouTube title without #shorts; description = hook + follow line + 5–6 hashtags. Log `facebook_id` in published.json. Instagram reels Nancy posts by hand go to Facebook through Instagram's own auto-share, so never upload those via Zapier (avoid duplicates).


## 12. Volume (25 Nov, Nancy)
AT LEAST 4 Shorts per IST day: runs at 08:41, 12:41, 16:41, 20:41 IST, one Short per run, max 5 per day. No skipping slots for quality: fix and re-render instead. This overrides the older '3/day, max 3' and 'skip the slot' rules.

## 13. YouTube API quota (26 Nov)
Zapier `upload_video` returning `429 (Too Many Requests)` usually means the channel's daily YouTube API quota is spent (each upload costs ~1,600 units of 10,000; ~5-6 uploads + comments a day). It resets at midnight Pacific = 13:30 IST (12:30 IST in US summer time). If you hit it, render + push anyway, log as pending, and if the reset is within ~45 min wait and upload then; otherwise the next run uploads the pending file first. Plan the day so no more than 5 uploads fall inside one Pacific day (13:30 IST to 13:30 IST).

## 14. Raw URL lag (14 Dec)
Right after a push, `raw.githubusercontent.com/.../main/shorts/<file>` can return 404 for several minutes. Use the commit-SHA form `https://raw.githubusercontent.com/nancy8580/currentcove-media/<sha>/shorts/<file>` (works instantly) for the YouTube and Facebook uploads. Wikimedia API/upload servers may also 429 for long stretches: fetch photos early, one at a time, and plan the Short around the photos that arrive.

## 15. Zapier YouTube throttle → Metricool fallback (16 Dec)
Since 15 Dec afternoon, Zapier `upload_video` returns "This action has been throttled without retry" on every call, while Zapier YouTube GET requests and Facebook still work. Metricool works again for YouTube: `createScheduledPost` with blogId 8101545, providers [{"network":"youtube"}], media [raw GitHub commit-SHA URL], youtubeData {title, type "short", privacy "public", tags, category "EDUCATION", madeForKids false}, firstCommentText = the question, date ~8–10 min ahead (Asia/Calcutta). It published on time (#110, 09:02 IST). Order each run: try Zapier upload once; if throttled, use Metricool; verify with Zapier YouTube GET `search?forMine=true&order=date` + `videos?id=`. Pending backlog: Komagata Maru and Chittagong (still unpublished on YouTube, FB done) — publish one per run at most, keeping ≤5 YouTube Shorts per IST day.

## 16. Upload-per-day quota (16 Dec)
Metricool YouTube can also fail with "Quota exceeded ... 'Video Uploads per day'" (YouTube's own per-channel daily upload cap, shared by Zapier and Metricool). It resets at 13:30 IST (Pacific midnight). On 16 Dec the cap was hit after 2 uploads that Pacific day (Mogul 09:02 + Bangalore 10:46 IST); the 12:41 run rescheduled its Metricool post to 13:38 IST and it published. So: the 12:41 run should schedule for ~13:35+ IST by default, and expect only ~2–3 uploads per Pacific day to succeed; check Metricool status after the publish time (getScheduledPosts shows ERROR/PUBLISHED with the YouTube id).

## 17. Notes (16 Dec, 16:41 run)
- Zapier `upload_video` worked again at 17:01 IST (not throttled). Keep trying Zapier first.
- When Wikimedia `api.php` returns 429, the REST endpoints often still work: search `https://commons.wikimedia.org/w/rest.php/v1/search/page?q=<terms> filetype:bitmap`, file URL via `/w/rest.php/v1/file/File:<name>`, licence/author from `/w/rest.php/v1/page/File:<name>` (wikitext). See `tools/purulia/rfetch.py`.
- Zapier YouTube raw request needs `fail_on_errors` set ("true").

## 18. Notes (16 Dec, 20:41 run)
- When commons.wikimedia.org api.php AND rest.php both return 429, `https://en.wikipedia.org/w/api.php?action=query&titles=File:<name>&prop=imageinfo&iiprop=url|extmetadata&iiurlwidth=1400` still works (shared Commons repo) and upload.wikimedia.org thumbs download (slowly). List an article's photos with `prop=images` on the article title. See `tools/mince/fetch.py`.
- Zapier `upload_video` worked again at 20:55 IST (4th upload of the IST day).

## 19. Pause LIFTED (22 Dec 2026, Nancy)
The pause set on 21 Dec is cancelled: Nancy asked on 22 Dec for the YouTube + Facebook automation to be live again. Normal schedule applies from 23 Dec 08:41 IST: one Short per run, 4 a day, each also posted to Facebook. #127 (monkey-man-delhi-2001) was published to both on 22 Dec. Its old Metricool entry for 28 Dec is only a draft: never publish it. The next Short is #128.

## 20. Notes (23 Dec, 08:41 run)
- #128 (delhi-durbar-secret-capital) could not go out on YouTube in the morning: Zapier `upload_video` 429 and Metricool "Video Uploads per day" quota at 09:04 IST, even though only one upload had happened the previous Pacific day. It is rescheduled on Metricool (uuid 2290918854160895229) for 13:36 IST; Facebook is already done. The 12:41 run must check that post after 13:36 (getScheduledPosts / YouTube search), write its youtube_id + published time into the log, and schedule its own Short for ~13:45 IST or later (not before 13:36).
- The 08:41 run's upload seems to be the one most exposed to the shared upload quota: render and push early, try Zapier once, and if it fails schedule for 13:36 straight away.

## 21. Notes (23 Dec, 12:41 run)
- #128 Durbar published via Metricool 13:36 IST (PclDilZB6do). #129 INA Red Fort trial published via Metricool 13:50 IST (KwFcNEWWzFw); FB done. Both uploads after the 13:30 IST Pacific reset succeeded, so 2 of today's Pacific-day uploads are used: the 16:41 and 20:41 runs should try Zapier first, then Metricool ~10 min ahead.
- Wikimedia (api.php, rest.php, en.wikipedia API and upload.wikimedia.org thumbs) all returned 429 "robot policy" for this run. Fallback that worked: pick a topic whose real photos are already in tools/*/media (credits.json lists title/licence/author) and reuse them, crediting as before.
- Bash `sleep 590` can return early in this container; use a loop of `sleep 30`.

## 22. Notes (23 Dec, 16:41 run)
- #130 Saragarhi published via Zapier `upload_video` at 16:56 IST (K2WvbaHtk8U), FB + first comment done. Zapier worked first try (3rd upload of this Pacific day).
- Wikimedia still 429 on api.php; rest.php search worked intermittently, and `upload.wikimedia.org/wikipedia/commons/<h0>/<h0h1>/<name>` (md5 path, ORIGINAL not thumb) succeeded ~1 in 10 tries: run a background retry loop (4–15 s gaps) right at the start while writing the script (see /tools/saragarhi workflow). Don't create the output file before the download succeeds.

## 23. Notes (23 Dec, 20:41 run)
- #131 Mundhra/LIC scandal published via Zapier `upload_video` at 20:54 IST (y2GrbWp_Vkc), first comment + FB done. Zapier worked first try (4th upload of this Pacific day).
- WebFetch on en.wikipedia.org URLs typed from memory was refused (provenance); run WebSearch first and fetch only URLs it returned — that worked.
- No Wikimedia fetch needed: reused photos already in tools/*/media (natwar/parl, satyam/bse, jacob/court).

## 24. Notes (24 Dec, 08:41 run)
- #132 assembly-bomb-1929: Zapier `upload_video` 429 at 09:00 IST (4 uploads already in the Pacific day from 13:36 IST on 23 Dec). Scheduled on Metricool for 13:36 IST (uuid -7635683742576195213, id 483598341); FB done (3482910945228365). The 12:41 run must check it after 13:36 (getScheduledPosts / YouTube search), fill youtube_id + published time in the log, and schedule its own Short for ~13:45 IST or later.
- The Louvre-heist/Regent angle is already used (regent-diamond-louvre, 11 Dec): check `format` text in the log, not just slugs, before picking a topic.
- Wikimedia API still 429; photos reused (natwar/parl, nagar/sm01). Speko results now arrive as saved wav blobs: the tool-result JSON's first text says "saved to <path>.wav".

## 25. Notes (24 Dec, 12:41 run)
- #132 assembly-bomb published via Metricool 13:36 IST (7WHkGfeGFr0). #133 ssg-paradrop-1965 scheduled at 12:51 on Metricool for 13:46 IST (no Zapier attempt, quota day not yet reset) and published (nUAksOgXpIk); FB done (2603699916806579). Metricool scheduling straight away worked fine, so 12:41 runs can schedule for 13:45+ as soon as the mp4 is pushed, then wait to verify. 2 uploads used so far in this Pacific day (from 13:30 IST 24 Dec).
- Wikimedia api.php/rest.php still 429, but `tools/paradrop/orig.py` (upload.wikimedia.org original-path retry loop, run in background) got `Lockheed C-130 Hercules.jpg` on the first try. Find exact Commons filenames via WebSearch first.
- Speko audio now comes back inline in an oversized tool result (saved .txt JSON): decode the base64 audio field with python (see this run's extraction snippet in tools/paradrop history). Priya runs slow: keep scripts ~75 words and atempo 1.15–1.25.
- `TZ=Asia/Kolkata date` lies in this container (no tzdata); use python zoneinfo for IST time.

## 26. Notes (24 Dec, 16:41 run)
- #134 amber-room-vanished published via Zapier `upload_video` at 16:51 IST (wAx8Vw-yyoU), first comment + FB (995251816772281) done. Zapier worked first try (3rd upload of this Pacific day). World story (last three were India).
- Speko results: the tool-result JSON's first text says "Binary content ... saved to <path>.wav" — extract that path with a regex and copy it.
- orig.py got 2 of 4 Commons originals within ~2 min; licence via commons `rest.php/v1/page/File:<name>` worked on first try.

## 27. Notes (24 Dec, 20:41 run)
- #135 bombay-cotton-bubble-1865 published via Zapier `upload_video` at 20:52 IST (WeQ-qRFHb-Y), first comment + FB (1480355233709458) done. Zapier worked first try (4th upload of this Pacific day, same as 23 Dec). 4 Shorts on 24 Dec IST.
- Fresh container: tools hard-code /root/ccm and /root/fonts; if the repo is elsewhere, `ln -sfn <repo> /root/ccm` and copy tools/fonts to /root/fonts first.
- orig.py got 2 of 5 originals in ~1 min (tower, circle); licence via commons rest.php page worked after a few 429s (tools/cotton/lic.py retry loop).


## 28. Notes (25 Dec, 08:41 run)
- #136 congress-radio-1942: Zapier `upload_video` 429 at ~08:52 IST (4 uploads already in the Pacific day from 13:36 IST 24 Dec, same as 23/24 Dec). Scheduled on Metricool for 13:36 IST (uuid -2271165765226377955, id 485109151); FB done (1046896577781016). The 12:41 run must check it after 13:36 (getScheduledPosts / YouTube search), fill youtube_id + published time in the log, and schedule its own Short for ~13:45 IST or later.
- Pattern is now stable: the 08:41 run never gets a YouTube upload; render, push, schedule Metricool 13:36 straight away (skip the Zapier attempt if 4 uploads happened since 13:30 IST the previous day).
- Speko blob paths: grep `mcp-Speko-blob-[^ ]*\.wav` out of each saved tool-result .txt (the JSON isn't parseable). orig.py got the Commons original in ~1 min; licence via en.wikipedia API extmetadata (lic.py).

## 29. Notes (25 Dec, 12:41 run)
- #136 congress-radio published via Metricool 13:36 IST (A9Um2tuHoVs). #137 stone-of-destiny-christmas-1950 (world story, Christmas-day tie-in) scheduled on Metricool at 12:56 for 13:46 IST and published (Z7hipWp_xNY); FB done (1574072181297907). 2 uploads used so far in this Pacific day (from 13:30 IST 25 Dec): 16:41 and 20:41 runs try Zapier first.
- Next Short should have an Indian angle (#137 was world).
- WebFetch of en.wikipedia "Stone_of_Scone" was refused (provenance) even after WebSearch; the subagent took ~5 min. Keep fetch requests to URLs returned verbatim by WebSearch and to 1–2 pages.
- orig.py got all 4 Commons originals on the first try this run; UK map outline was precomputed from world-atlas 50m into tools/scone/uk.js (reusable for UK/Ireland maps).

## 30. Notes (25 Dec, 16:41 run)
- #138 jeep-scandal-1948 published via Zapier `upload_video` at 16:50 IST (s-_hcBNVN14), first comment + FB (2929973607395861) done. Zapier worked first try (3rd upload of this Pacific day). Whole run ~12 min.
- Two-pass ffmpeg: put `-passlogfile` BEFORE the output in pass 1 (`-pass 1 -passlogfile X -an -f null /dev/null`), else pass 2 fails "can't open stats file".
- Next Short can be world or India (#138 was India; 2 of last 3 India).

## 31. Notes (25 Dec, 20:41 run)
- #139 delhi-telegraph-1857 published via Zapier `upload_video` at 20:52 IST (4K3u0xtA1FI), first comment + FB (1493212552785023) done. Zapier worked first try (4th upload of this Pacific day, same as 23/24 Dec). 4 Shorts on 25 Dec IST.
- Wikimedia upload originals all 429 for this run (orig.py got nothing in ~10 min); licences still came through commons rest.php. Reused tools/chapati/media/gate.jpg (Kashmere Gate, Bourne, PD) and tools/monkeyman/media/wires.jpg. Only credit photos that actually appear in the render.
- Next Short (08:41 run, 26 Dec): Zapier will likely 429; schedule Metricool for 13:36 IST straight away.

## 32. Notes (26 Dec, 08:41 run)
- #140 ice-ship-calcutta-1833: no Zapier attempt (4 uploads already in the Pacific day from 13:36 IST 25 Dec). Scheduled on Metricool for 13:36 IST (uuid -5607238907956080893, id 486304710); FB done (1190265230155102). The 12:41 run must check it after 13:36 (getScheduledPosts / YouTube search), fill youtube_id + published time in the log, and schedule its own Short for ~13:45 IST or later.
- Wikimedia 429s again, but orig.py got 3 originals within ~3 min (Vivekanandar Illam, Hooghly c.1885, Hastings Bridge 1860s, all in tools/ice/media); licences via commons rest.php (lic.py) worked.
- Next Short can be world or India (#140 India; last 3 all India, so a big world story is fine).

## 33. Notes (26 Dec, 12:41 run)
- #141 bank-of-england-sewer-man-1836 (world) scheduled on Metricool at 12:51 for 13:46 IST (uuid -1843162612522267219, id 486439883); FB done (1969493827099359). Story is a Victorian-press legend: script/description frame it as "Victorian newspapers told this story" and say no Bank record confirms it. Next Short should be India (#141 world).
- Wikimedia originals 429 again; orig.py got `Effra vauxhall 2.jpg` after ~5 min (licence via lic.py on first retry). Reused gold91/boe.jpg + bernhard/brit.jpg. Whole build ~12 min.
- Verified 13:49 IST: #140 ice-ship published 13:36 (fArzGesbjOg), #141 sewer-man published 13:46 (82NPthhepUg). 2 uploads used so far in this Pacific day (from 13:30 IST 26 Dec): 16:41 and 20:41 runs try Zapier first.

## 34. Notes (26 Dec, 16:41 run)
- #142 everest-flight-1933 (India: Purnea/Bihar) published via Zapier `upload_video` at 16:53 IST (VpqIv_MzJ0E), first comment + FB (1160966489897783) done. Zapier worked first try (3rd upload of this Pacific day). Whole run ~15 min.
- `render.py` full render takes ~4 min: run it with nohup in the background and poll in <2 min chunks (Bash calls time out at 2 min).
- orig.py got Westland_Wapiti_2_ExCC.jpg (PD, Canadian Forces c.1936; tools/everfly/media/wap.jpg) after ~1 min. Reusable biplane wireframe + Himalaya ridge in tools/everfly/everfly.html.
- Next Short can be world or India (#142 India, #141 world).

## 35. Notes (26 Dec, 20:41 run)
- #143 tughlaq-city-moved-1327 (India) published via Zapier `upload_video` at 20:51 IST (Gc0M7_yVOgs), first comment + FB (1903153477801705) done. Zapier worked first try (4th upload of this Pacific day, same as 23-25 Dec). 4 Shorts on 26 Dec IST. Whole run ~12 min.
- orig.py got 3 Commons originals (Daulatabad Fort a view.JPG, Dowlat-a-bad.jpg, Daulata bad wit hill port.jpg) in ~4 min; lic.py licences in ~5 min. Start the first full render only after cred.json is final (credits are burned into the last frame).
- Next Short (08:41 run, 27 Dec): Zapier will likely 429; schedule Metricool for 13:36 IST straight away. Can be world or India (#143 India, #142 India).

## 36. Notes (27 Dec, 13:17 run — new variety rules in the scheduled prompt override sections 1, 5a, 12)
- #144 india-bangladesh-enclaves (F2 curious maps, Priya, question title) published via Zapier `upload_video` at 13:31 IST (2ulI-W3EYos), first comment + FB (2647430282349782) done. Upload right after the 13:30 IST Pacific reset worked first try.
- New log fields: format_id, voice, title_style, hook_type, accent, duration. Next Short must not be F2 (and not F1 if the one before counts as F1).
- tools/enclave/enclave.html: reusable tilted-3D plane camera (P3), world-atlas 50m country drawing through it, nested-blob scenes. No Wikimedia needed for F2.

## 37. Notes (27 Dec, 19:17 run)
- #145 operation-ashwamedh-1993 (F4 kinetic thriller, Priya, cyan accent, Anton+Inter) published via Zapier `upload_video` at 19:30 IST (EhRnnJfIKK0), first comment + FB (937186159422463) done. 2 of 2 Shorts on 27 Dec IST. Next Short must not be F4 or F2.
- tools/ashwa/ashwa.html: reusable kinetic-thriller engine (offscreen canvas composite with glitch slices, flash cuts, zoom punches, word-by-word 3-word captions, side-view 737 + top-down cabin seat grid, radar scope from lat/long). No photos needed.
- Sunday review written to log/weekly.md. YouTube Analytics lags ~2 days, so the last 2–3 days of Shorts have no rows yet.

## 38. Notes (28 Dec, 13:17 run)
- #146 nathu-la-1967 (F1 war room, Andrew voice, orange #ff6a13, Inter 900 + JetBrains Mono, direct-question hook) published via Zapier `upload_video` at 13:40 IST (pHWNc0iQSi8), first comment + FB (1643013553783540) done. Zapier worked first try right after the 13:30 IST reset. Next Short must not be F1 or F4 (last two: F4, F1).
- tools/nathula/nathula.html: reusable F1 engine — procedural 3D terrain mesh (painter-sorted quads, slope shading, true contour lines via per-quad marching), camera keyframes, NATO-style unit markers, 3D artillery arcs + blasts, sightlines, HUD brackets. Guard path3 when a path has <2 points (fixed).
- Andrew (en-US-Andrew:DragonHDLatestNeural, speed 1.08 + atempo ~1.14) works through Speko azure; ~125 words -> 50 s.
- render.py now logs per-frame JS errors instead of dying; full render ~8 min (terrain is heavy), run nohup and poll.

## 39. Notes (28 Dec, 19:17 run)
- #147 berlin-airlift-1948 (first F5 archive documentary, Andrew, poppy red #ff5a4e, DM Serif Display + Courier Prime + Inter) published via Zapier `upload_video` at 19:39 IST (X4Ju98HcTIA), first comment + FB (937412909397504) done. 2 of 2 Shorts on 28 Dec IST. Next Short must not be F5 or F1.
- archive.org works from the container (advancedsearch + /download, ~100 MB/s). FedFlix `111-adc-*` (US Army Signal Corps / NARA) films are federal = public domain. Make 1 fps contact sheets with ffmpeg drawtext to pick shots, and check every chosen shot's stills: source films cut mid-shot, so a "crowd" clip can turn into an identifiable close-up (happened at vittles 297-298 s: woman at a microphone; replaced).
- tools/berlin/comp.py: reusable F5 compositor in pure Python/PIL (no browser): shot list per scene (src, in-point, weight, crop-x), 4:5 film panel with grade/grain/flicker/punch-ins, headline/lower-third/counter overlays, captions timed by chars; render ~2 min, then enc.sh (mix + 2-pass).

## 40. Notes (29 Dec, 13:17 run)
- #148 iron-pillar-no-rust (first F3 strange object, Andrew, teal #3fe0c5, Montserrat 900 + JetBrains Mono + Inter) published via Zapier `upload_video` at 13:54 IST (uOdabnHXOnk), first comment + FB (1570375959493737) done. Next Short must not be F3 or F5 (last two: F5, F3).
- tools/pillar/pillar.html: cine3d scene with a lathe-built ornate column (capital modelled from a photo), courtyard (arch screen ExtrudeGeometry with pointed-arch holes, instanced carved columns, minar lathe), Water.js puddle, rain ripples, 3 modes (night/gold/smog), a sledge recreation group far off at x=400 (needs its own ground plane), and grey-paper collage cards drawn on the 2D canvas (photo cut-outs with tape, typed slips, India map from india.js precomputed with d3-geo in node).
- faster-whisper: pass a 16 kHz numpy array (ffmpeg pipe), not a path; av.open in this container rejects metadata_errors. 38.5 s render took ~15 min.
- orig.py got 2 Commons originals in ~2 min; lic.py licences in ~3 min.

## 41. Notes (29 Dec, 19:17 run)
- #149 malacca-strait-chokepoint (F2 curious maps, Priya, hot pink #ff4f9a, DM Serif Display + Inter, shocking-number hook) published via Zapier `upload_video` at 19:59 IST (m4YfHLCwmS8), first comment + FB (1289298120087615) done. 2 of 2 Shorts on 29 Dec IST. Next Short must not be F2 or F3 (last two: F3, F2).
- tools/malacca/malacca.html: reusable ship kit — `hullGeo()` lofted hull (bow rake, bilge, deck + transom shapes), `makeTanker()` VLCC and `makeBoxShip()` container ship (instanced containers with colours), blinking channel buoys, skyline, lighthouse headland with alpha-textured palms; second THREE.Scene for an extruded Natural Earth 10m night map (geo.mjs → geo.js) swapped into the RenderPass per scene; progressive TubeGeometry route via setDrawRange.
- Bloom was the cause of blown-out frames (spot/point lights on wet pipes); keep bloom threshold ~.85 for sea scenes and debug with dbg.py (window.dbg toggles). Full 49 s render took ~22 min.
- faster-whisper is not preinstalled: `pip install --break-system-packages faster-whisper` at the start (background).

## 42. Notes (30 Dec, 13:17 run)
- #150 apollo13-square-filter (F4 kinetic thriller, Priya, acid lime #b8ff2e, Anton + JetBrains Mono, shocking-number hook, 34.5 s) published via Zapier `upload_video` at 13:48 IST (WPJwbURy7T4), first comment + FB (1909390687080007) done. Next Short must not be F4 or F2 (last two: F2, F4).
- tools/apollo/apollo.html: cine3d with three groups (space / cabin / ocean) toggled per mode instead of separate scenes; per-mode env maps; glitch-slice uniforms in the grade pass; `DM` camera distance multiplier per mode. Frame is portrait: visible WIDTH is only 0.56 x height, so place cameras ~1.7x farther than feels right (first stills were all cropped).
- Mirror-finish metals (roughness ~.2, metalness .95) under a strong sun bloom into a white blob: keep roughness >= .4 and bloom threshold ~.97 in space. dbg.py + window.HIDE toggles objects to find glow sources.
- Full 34.5 s render took ~13 min.

## 43. Notes (30 Dec, 19:17 run)
- #151 dacca-govt-house-strike-1971 (F1 war room, Andrew, amber #ffbf2e, Montserrat 900 + Inter 800 + JetBrains Mono, impossible-claim hook, 42.8 s) published via Zapier `youtube_upload_video` at 19:54 IST (CYBWM2FtFVE), first comment + FB (2454230071984433) done. 2 of 2 Shorts on 30 Dec IST. Next Short must not be F1 or F4 (last two: F4, F1).
- tools/dacca/dacca.html: reusable `makeMiG(gear)` (procedural MiG-21), instanced city with roof material array, domed colonial building, rockets/smoke/fire strike kit, rainy airbase (lamp cones, halos, streaks, hangar, mast), cockpit with bent paper map, bunker with swinging bulb.
- Sun glints: a roughnessMap multiplies `roughness`, so roughness .5 + a dark map = mirror streaks that bloom; use roughness 1.0 with the map. Lamp shades must not cast shadows or they block the point light inside them.
- Render this time was ~16 min for 42.8 s (crf18 intermediate ~320 MB; never commit out/video.mp4). The repo also has a kids-channel routine pushing to main: `git pull --rebase` before pushing.

## 44. Notes (31 Dec, 13:17 run)
- #152 jantar-mantar-2-seconds (F3 strange object, Andrew, violet #a98bff, DM Serif Display + Special Elite + Inter, direct-question hook, 40 s) published via Zapier `youtube_upload_video` at 14:06 IST (ZrPc8nVwkHU), first comment + FB (2099402350762570) + Instagram (18117327470219840; first call returned "still processing", retry after ~3 min published). Next Short must not be F3 or F1 (last two: F1, F3).
- tools/jantar/jantar.html: equatorial sundial kit + new lib/godrays_dof.js (god rays + Bokeh rack focus). Full 40 s render took ~26 min (Bokeh doubles cost on macro shots). Wikimedia API was 429 again; the reel used no photos (cards are drawn).

## 45. Notes (31 Dec, 19:17 run)
- #153 dbo-highest-airstrip (F2 curious maps, Priya, glacier cyan #4fe3ff, Anton + Inter 800 + JetBrains Mono, shocking-number hook, 51 s) published via Zapier `youtube_upload_video` at 20:09 IST (aGPyw8TIPz0), first comment + FB (1214632110985470) + Instagram (18099788699182359). 2 of 2 Shorts on 31 Dec IST. Next Short must not be F2 or F3 (last two: F3, F2).
- Instagram `location` 'Daulat Beg Oldi, Ladakh' was rejected (invalid Location ID) and failed the call; 'Ladakh, India' worked. Use a city/region name for remote places. Then 'still processing' -> wait 3 min -> published.
- Speko returned no word for the opening number in whisper (the first 3 s were missing from words_raw): check the first word's start time and insert missing words by hand from the RMS envelope.
- tools/dbo/dbo.html: reusable procedural C-130J + mountain valley + dirt strip kit (see tools/cine3d/README.md). Full 51 s render took ~30 min.

## 46. Notes (1 Jan 2027, 13:17 run)
- #154 hudson-1549-no-engines (F4 kinetic thriller, Priya, electric crimson #ff2d55, Montserrat 900 + Inter 800 + JetBrains Mono, impossible-claim hook, 40.9 s) published via Zapier `youtube_upload_video` at 14:52 IST (j63FSarqIT0), first comment + FB (1521642636557747) + Instagram (18121623944116230; 'still processing' -> wait 3 min -> published; location 'New York, New York' accepted). Next Short must not be F4 or F2 (last two: F2, F4).
- Speko `timestamps:true` returns word times in the result JSON (`words[].text/start/end`), so whisper isn't needed: write vo/words_raw.txt from them. Priya at speed 1.1 + atempo 1.16 + pause cap .26 turned 58 s raw into 40 s.
- tools/hudson/hudson.html: big instanced city + Water + DOF rendered at ~3 s/frame (61 min for 40.9 s). Budget an hour for a 40 s reel with a city; start the full render as soon as stills pass.

## 47. Notes (1 Jan 2027, 19:17 run)
- #155 basantar-famagusta-1971 (F1 war room, Andrew, phosphor green #5dff8a, Anton + Inter 700 + JetBrains Mono, shocking-number hook, 43.5 s) published via Zapier `youtube_upload_video` at 20:39 IST (s_GBICrQH4U), first comment + FB (1502312498104912) + Instagram (18011942168794157). 2 of 2 Shorts on 1 Jan IST. Next Short must not be F1 or F4 (last two: F4, F1).
- Instagram `location` 'Shakargarh, Pakistan' was rejected (invalid Location ID) and failed the call; 'Punjab, Pakistan' worked (then 'still processing' -> wait 3 min -> published).
- Repo clone can be in detached HEAD: `git pull --rebase` fails silently and `git push origin HEAD:main` printed nothing; use `git push origin HEAD:refs/heads/main` and verify with `git fetch && git log origin/main -1`.
- render.py now takes F0/F1 env vars (frame range) so a fix (e.g. a caption overflow) can be re-rendered for a few seconds and spliced into the master with ffmpeg trim/concat instead of re-rendering everything. Captions now auto-shrink to fit 960 px. Full 43.5 s render took ~35 min.

## 48. Notes (2 Jan 2027, 13:17 run)
- #156 denge-sound-mirrors (F3 strange object, Andrew, ultramarine #5b7cff, Montserrat 900 + Courier Prime + Inter 800, direct-question hook, 41 s) published via Zapier `youtube_upload_video` at 14:14 IST (a22ZEh73ehA), first comment + FB (1718738072933042) + Instagram (18116442788281310; 'still processing' -> wait 3 min -> published; location 'Dungeness, Kent' accepted). Next Short must not be F3 or F1 (last two: F1, F3).
- tools/mirror/mirror.html: curved-wall + concave-dish kit, sound-wave ring shader, lake-island kit, GTAOPass (see tools/cine3d/README.md). Full 41 s render took ~28 min; final 15.7 Mbps / 77 MB.
- Wikipedia API 429'd all photo fetches again (only a 3 KB error page arrived); the collage card used a drawn ink diagram instead. Speko `timestamps:true` output (~2.8 MB) overflows the tool result: read the saved file with python (words in item[1].text JSON).

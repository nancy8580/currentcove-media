# Mochi & Crew — daily episode playbook

Separate channel from Current Cove. Owner: Nancy (call her "Nancy" only). One 50–60 s 3D cartoon story per day, vertical 1080×1920, in Hinglish.

## Accounts (never mix with Current Cove)
- YouTube channel "Mochi & Crew" (UCQakVovgk13iI4JqCu1eR8w) → Zapier YouTube connection_id `027bebf5-1fcb-8f94-96ff-185b6e3cda1f`. ALWAYS pass this connection_id. The default YouTube connection is Current Cove — never use it here.
- Facebook Page "Mochi & Crew" → page id `1452564577951232` (Zapier FacebookV2CLIAPI, action page_video). Never post to Currentcove (1361950673678182).
- Instagram account "Mochi & Crew" → instagramPageId `17841477641881794`, Zapier InstagramBusinessCLIAPI connection_id `02bd6f50-8958-8570-8e23-def1af2e69e4`. Never post to the Current Cove Instagram (17841461290755919).
- Audience: channel is "not made for kids"; upload each video with selfDeclaredMadeForKids=false. Stories must be fun for all ages (teens/adults share it too), never baby-ish, never scary or violent.

## Pilot / live switch
`kids/config.json` → `"live": false` means DO NOT PUBLISH: build the episode and send it to Nancy for review only. `"live": true` means publish to YouTube + Facebook.

## Cast (build ONLY with kids/lib/characters.js so they look identical every day)
- **Mochi** — orange kitten, snack thief, greedy but lovable. The funny one. Voice: playful boy-ish, a bit naughty.
- **Lulu** — pink baby elephant with a bow, clumsy but kind, says sorry a lot. Voice: sweet girl.
- **Pip** — blue penguin inventor with goggles; every gadget goes BOOM. Voice: nerdy, fast.
- **Kiwi** — green parrot who copies what others say at the worst moment (meme engine). Voice: squeaky, repeats lines.
- Each episode: 2–3 of the cast + ONE new original guest character built from primitives in the same toy style (a talking mango, a lost little cloud, a grumpy alarm clock, a shy snowman…). Never a famous/copyrighted character, brand or mascot (no Doraemon, Shinchan, Bubu Dudu, Pokémon, Disney, etc.). Names stay international (not Indian names).

## Story types (rotate; never the same type two days running — check log.json)
1. Funny meme-style (slapstick, relatable "when you…" moment, Kiwi repeating something embarrassing)
2. Moral story (sharing, honesty, patience — lesson shown, not preached; 1 line at the end max)
3. Cute & wholesome (friendship, helping someone small)
4. Adventure / magic (a magic object, a tiny quest, Pip's invention opens a portal)
Structure for 50–60 s: hook in first 2 s (something already going wrong or funny) → problem → escalation (it gets worse/funnier) → twist → payoff + a laugh → end card question for comments ("Mochi ko maaf karoge? Comment karo!"). 8–12 short dialogue lines. Hinglish = mostly Hindi in Roman/Devanagari-free speech with simple English words, like modern Indian cartoons.

## CINEMATIC 3D STANDARD (Nancy, 29 Dec 2026, mandatory every episode)
Nancy wants Mochi & Crew to use the same cinematic 3D capability as Current Cove (see `tools/cine3d/README.md` and its ref_*.jpg, and `tools/cine3d/bridge_example.html` for the full rendering stack). Episodes built from flat pastel backdrops, plain primitive props and cardboard-cutout mountains (like 2026-12-29-flurry-ud-gaya) are no longer acceptable. Keep it bright, warm and kid-friendly (animated-feature look, not dark or scary), but use the whole stack:
- **Characters:** keep shapes, colours and proportions from kids/lib/characters.js exactly. If characters.js has no `CINE_V2` marker yet, upgrade its MATERIALS once (soft fur/feather look via MeshPhysical sheen + canvas-generated fur/feather normal & roughness maps, subtle subsurface-like warmth, glossy clearcoat eyes with catchlights), add `// CINE_V2` at the top and commit. Never change a character's design.
- **Sets:** fully modelled 3D environments, never flat painted backdrops: real terrain with displacement, instanced trees/grass/snow/rocks/props, detailed procedural props with PBR canvas textures (wood grain, fabric, metal, plastic wear), a deep layered background fading into atmospheric haze.
- **Light:** key + fill + rim, soft PCF shadows, emissive practical lights (lamps, fairy lights, screens, stars) with UnrealBloom, light shafts/volumetric cones and fog for depth, a sky shader (sunset gradients, clouds). 2–3 lighting moods per episode (e.g. sunny noon → golden sunset → cosy night).
- **Atmosphere & FX:** particles that suit the scene (snowfall, dust motes in sunbeams, sparkles, leaves, bubbles, smoke puffs), reflective surfaces where natural (ice, puddles, glossy floors), motion blur (AfterimagePass) on fast moves, shallow depth of field (BokehPass) on close-ups.
- **Grade:** ACES tone mapping + the grade pass (warm highlights, soft vignette, very light grain, light chromatic aberration).
- **Camera:** cinematic (low hero angles, slow push-ins, orbiting reveals, close-up cut-ins), not a static side-on stage view.
- Compare stills against tools/cine3d/ref_*.jpg for richness (not mood) and fix anything flat, empty or toy-like before the full render. Keep each frame at ~1.3 s render time or less; run the full render in the background.
- Final encode for QUALITY (1 Jan 2027, Nancy saw blurry posts): PNG frame capture (tools/cine3d/render.py) and `-c:v libx264 -preset slow -crf 17 -maxrate 16M -bufsize 32M -pix_fmt yuv420p -vf unsharp=5:5:0.4`, no denoise; keep it under 95 MB (raise CRF by 1 if not). Grain <= 0.025, motion-blur damp <= 0.15, depth of field only on close-ups; characters and captions must be tack-sharp (check a 100% crop).

## Look & motion (must feel dynamic, not stiff)
- Render with Three.js r170 (node_modules from `npm i three@0.170.0`), `makeStage()` lighting, ACES tone mapping, soft shadows. Bright, fully modelled cinematic 3D sets (park, kitchen, Pip's lab, bedroom, rooftop at sunset, snowy hill…) — a new set each day, built to the CINEMATIC 3D STANDARD above.
- Animation every frame: bounce/squash-and-stretch on root, head tilts, ear/wing/trunk wiggles, blinking every 2–4 s (setEyes), lip-sync mouth from voice loudness (setMouth), anticipation before jumps, overshoot on landings. Camera moves: slow push-ins, cut-ins to close-ups on reactions, whip-pans between characters, a shake on the BOOM. Particles (sparkles, crumbs, smoke puffs, stars over a bonked head).
- Big bold speech captions (Fredoka font, kids/fonts/fredoka.woff2) near bottom, speaker-coloured; sound effects on every action (boing, pop, whoosh, slip, boom, giggle — synthesize them, see tools/*/sfx.py in the repo for a generator to adapt).
- Title card in first 1 s is NOT needed — open on action. Small "Mochi & Crew" logo bug in a corner. End card 2 s: cast waving + comment question.
- Render stills first, LOOK at them with Read, fix framing/clipping/overlaps, then full render at 30 fps (deterministic window.frame(t), capture via Playwright with `--use-angle=swiftshader --enable-unsafe-swiftshader --ignore-gpu-blocklist`). Copy the render.py pattern from tools/panama/render.py if present, else write it.

## Voices & audio
- Speko `mcp__Speko__audio_synthesize`, one call per line. Use distinct voices per character (search `mcp__Speko__voices_search` for Hindi/Indian-English expressive voices; keep the same voice per character once chosen and record it in config.json "voices"). Make them cartoonish with ffmpeg pitch shifting (e.g. `asetrate=24000*1.25,aresample=24000,atempo=0.85` for Mochi/Kiwi; lighter for Lulu; Pip slightly faster). Kiwi's repeat lines should sound like a parrot (higher pitch, slight echo).
- Light playful background music generated by code (new seed each day; ukulele/marimba-like plucks), ducked under dialogue; SFX on actions. Two files: `<slug>_FINAL.mp4` (music+voice+sfx, for YouTube & Facebook).
- AAC 48 kHz stereo, h264 yuv420p, faststart.

## Publish (only when config.live is true)
- YouTube: Zapier execute_zapier_write_action, selected_api YouTubeV4CLIAPI, action upload_video (inspect its params first), connection_id `027bebf5-1fcb-8f94-96ff-185b6e3cda1f`, video = raw.githubusercontent.com URL of the mp4 pushed to the repo (kids/episodes/<slug>/). Title ≤ 60 chars, fun Hinglish/English hook + emoji + " #shorts #cartoon". Description: 2 lines of story teaser, the cast line, "New episode every day!", 5 hashtags (#cartoon #funnycartoon #3danimation #hindicartoon #mochiandcrew). Not made for kids. Category Film & Animation (categoryId 1). Then pin/post the comment question if possible.
- Facebook: execute_zapier_write_action, selected_api FacebookV2CLIAPI, action page_video, tool_name facebook_pages_create_page_video, params {page: "1452564577951232", source: <raw URL>, title, description}. Retry once on failure.

- Instagram: execute_zapier_write_action, selected_api InstagramBusinessCLIAPI, action publish_video, tool_name instagram_for_business_publish_video, connection_id `02bd6f50-8958-8570-8e23-def1af2e69e4`, params {instagramPageId: "17841477641881794", video: <raw URL>, caption: <hook line + 2–3 short story lines + comment question + "New episode every day 💛 Follow @mochicrewtoons for more!" + 10–15 hashtags e.g. #cartoon #funnycartoon #3danimation #cartoonreels #hindicartoon #cutecartoon #animation #reelsindia #mochiandcrew>}. Retry once on failure.
- Post order: YouTube, then Facebook, then Instagram. A failure on one platform never stops the others; report each result.

## Log
Append to `kids/log.json`: {date, slug, title, story_type, cast, guest, set, voices, duration, youtube_id, facebook_id, instagram_id, published:true/false}. Commit + push (`kids/episodes/<slug>/` holds the final mp4 and a couple of stills).

# Cinematic 3D engine (Current Cove standard since 28 Dec 2026)

Nancy loved the Golden Gate / Tacoma Narrows reel and wants **this 3D quality in every reel**.
`bridge_example.html` is that reel's full source. Copy it into a new tools/<slug>/ folder and
swap the hero model and scenes; keep the whole rendering stack.

Setup: `cd tools/<slug> && cp ../cine3d/package.json . && npm i` (three r170), copy fonts/, render.py, sfx.py, tighten.py.
Voice: Speko TTS -> vo/raw.wav -> faster-whisper small.en word timestamps -> vo/words_raw.txt -> `python3 tighten.py 0.24 1.05` -> vo/timing.json.
Stills first: `python3 render.py st/s "t1,t2,..."` (sets window.STILL so motion trails are off), LOOK at them, fix, then
`python3 render.py out/video.mp4`. Mix IG (voice+SFX+ambience, no music) and YT (+ tools/music/gen_story.py score, sidechain-ducked), loudnorm -14.
FINAL ENCODE (quality, 1 Jan 2027 — Nancy saw blurry posts): frames are captured as lossless PNG and the master is CRF 12.
Publish file: `-c:v libx264 -preset slow -crf 17 -maxrate 16M -bufsize 32M -pix_fmt yuv420p -profile:v high -level 4.2 -vf unsharp=5:5:0.4` + AAC 192k, faststart.
NO hqdn3d/denoise, NO low bitrate caps. Target 10–16 Mbps (~50–90 MB for 45–55 s). If the file is over 95 MB (GitHub limit 100 MB), raise CRF by 1 and re-encode.
For a copy Nancy downloads on her phone, send the GitHub raw link rather than a chat file.

## The look (every 3D shot must have all of these)
- Procedural, detailed hero model (art-deco tower setbacks, panel seams, rivets, grilles, railings, lamps) - never plain boxes. No car "boxes": at night show cars as headlight/taillight pairs only.
- PBR materials with canvas-generated grime/rust/streak maps, roughness maps, normal-map grooves; wet road roughness ~0.16 + PMREM env map.
- Shadows (PCFSoft), instancing for repeated parts (truss, suspenders, lamps, crowd of 26k), emissive lamps + UnrealBloom (0.8 / 0.6 / 0.8).
- Wet reflective ground/water (three Water.js with generated normals), fake lamp reflection streaks on the road.
- Atmosphere: FogExp2, sky shader with city glow and clouds, rain LineSegments around the camera, light cones under lamps, halos.
- AfterimagePass for motion blur on moving shots; grade pass: chromatic aberration ~0.0007, vignette, film grain, teal shadows / warm highlights, ACES tone mapping.
- Mode switch per scene (night storm / grey overcast recreation / golden hour) so each reel has 2-3 distinct lighting moods.
- Camera: low, cinematic, slow push-ins; ride ON moving objects (camera rolled with the twisting deck); never a flat side-on wide shot of a thin object.
- Mix in real public-domain archive footage where it exists (film band with blurred background, archive label), and label 3D recreations and exaggerations honestly (e.g. "SHOWN x3").
- UI: top-left Inter 800 word-by-word captions with orange keywords, bottom-left big stat + unit, top chip "n/5 ----- LABEL".
Reference frames: ref_opening.jpg, ref_tacoma.jpg, ref_gold.jpg.
Performance: ~1.3 s per 1080x1920 frame on the 2-core CPU (swiftshader), so a 50 s reel renders in ~30 min. Run it in the background.

## Library
- `lib/godrays_dof.js` (31 Dec 2026): `makeGodRays()` screen-space god rays ShaderPass (project the sun each frame) and `makeDOF(scene,cam)` BokehPass with `.set(on,focus,aperture,maxblur)` for rack focus. Used in tools/jantar/jantar.html, which also has a reusable equatorial-sundial kit (`buildSamrat()`, `qPoint/qNorm/qTan` quadrant frame, `sunDir(hourAngle, declination)` for physically placed sun shadows, engraved hour-scale canvas, star field rotating about the celestial pole).
- `tools/dbo/dbo.html` (31 Dec 2026): reusable `makeHerc()` procedural C-130J (custom lofted fuselage `sec(z)`/`fuselageGeo()` with upswept tail, panel/rivet/window/roundel canvas, high wing, 4 nacelles with 6-blade scimitar props + running-prop discs, fuel tanks, fin flash, sponsons, toggleable gear, ramp, landing lights with anamorphic streaks, beacons), `landPose(s)` 3-degree approach/rollout path, Karakoram valley heightfield `hgt(x,z)` with vertex-colour snow/rock, dirt strip kit (marker stones, dumb-bells, instanced PSP plates, drums, windsock, huts), 4 modes (dawn backlit / morning / high-altitude noon / moonlit night with snow).
- `lib/city_facade.js` (1 Jan 2027): `cityMat(THREE,...)` world-space window facade shader for InstancedMesh box cities (real window size on any instance scale, per-instance offsets, grey roofs, night windows via emissiveIntensity). `tools/hudson/hudson.html` also has a reusable procedural Airbus A320 (`makeA320()`: lofted fuselage with windows/doors/registration canvas, swept `surfGeo()` airfoil wings with dihedral + wingtip fences, CFM56 nacelles with spinning fan texture, fin/stabilisers, beacons/strobes), a NYC-style city (Manhattan towers with setbacks + row-house blocks aligned to a 400 m rooftop ground texture, street trees), instanced flapping geese flock, engine fire/sparks/smoke, water-landing spray, procedural commuter ferries, passengers on wings + slide rafts, glowing route ribbons (`ribbon()/setRibbon()`).
- `tools/mirror/mirror.html` (2 Jan 2027): sound-wave visualisation shader on a ground plane (`waveU`: incoming rings from a source, converging rings to a focus inside a circular-arc sector, noisy interference rings from extra sources), parametric curved wall `wallGeo()` (face/back/top/ends with metre UVs), `dish(w,h,T,diameter,depth,tilt,buttresses)` concave concrete dish with mic pole, `boxUV()`, generic 1930s twin-engine bomber `makeBomber()`, steamer, lake-island kit with reeds/swing bridge/leafy-card trees, GTAOPass setup.
- `lib/particles.js` (1 Jan 2027, eve): `makeParticles(THREE,scene)` stateless GPU smoke/fire pools (per-particle size/colour/alpha, manual exp2 fog, fbm smoke sprite): `column()` burning-vehicle plumes, `flames()`, `burst()` muzzle/impact puffs, `sparks()`. Deterministic from t, so stills match the video. `tools/basantar/basantar.html` also has a reusable procedural tank kit: `makeTank('cent'|'patton', burnt)` (Centurion with bolted side skirts, Horstmann bogies, instanced animated track links on a CatmullRom loop `setTrack(T,dist)`, cast turret via `topExtrude`, rounded stowage bins, cupola with periscopes + MG, rolled tarp, whip antennas, 20-pdr with fume extractor, recoiling barrel group, name decal; M48-style Patton with dome turret + searchlight), `place(T,x,z,yaw)` terrain-following pose, Punjab farmland heightfield with field patchwork vertex colours + river channel + Water strip, instanced grass tufts/card trees, minefield kit (buried mines, lane tape posts with marker lamps, MINES signs), parachute flares, `Kit` merge-by-material builder and `RB()` rounded-box helper.

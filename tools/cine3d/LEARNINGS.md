# Cinematic 3D: learnings log (read before every build, append after every build)

Nancy (30 Dec 2026): "you are performing well, I want you to improve more in that field." Every run must read this file,
apply it, and append 1-3 new concrete lessons at the bottom (what looked bad in stills and the exact fix).

## Quality ladder (score each still 1-10 on every line; all must be >= 8 before the full render)
1. Hero detail: silhouette reads instantly; close-ups show seams, bolts, wear, signage, text. No plain boxes or untextured cylinders.
2. Materials: every surface has a canvas map (colour + roughness, + normal/bump where it shows). Metals use metalness 0.6-0.95 with an env map; nothing pure white or pure black.
3. Light: clear key/fill/rim; one motivated hero light; no blown-out blobs (check bloom threshold >= 0.8 for bright scenes).
4. Depth: foreground element, mid hero, haze-faded background in most shots; fog density tuned so the far plane fades, not vanishes.
5. Atmosphere: particles that suit the scene (rain, dust in light beams, sparks, snow, smoke), light cones/halos.
6. Camera: low or dramatic angle, slow push or orbit, never static side-on; ride on moving objects when possible.
7. Grade: ACES + grade pass; teal shadows / warm highlights (or a deliberate alternative), vignette, light grain.
8. Variety: 2-3 lighting moods per reel and a different hero + palette from the previous reel (check log).

## Upgrades to use (beyond bridge_example.html)
- Depth of field: BokehPass (focus on hero, aperture ~0.0002-0.0008) on close-ups; rack focus between two subjects for drama.
- Ambient occlusion: GTAOPass or SAOPass at half resolution for contact shadows (big realism win on models and sets).
- God rays: additive cone meshes or a radial-blur pass from a bright source; dust particles inside the beam.
- Lens: subtle anamorphic streaks on bright lights (stretched additive sprites), a lens-flare sprite chain for the sun/headlights.
- Camera life: tiny procedural shake (0.02-0.05 units) on handheld-style shots, ease-in/ease-out on every move, occasional whip transition with motion blur.
- Smoke/steam/fire: billboard sprites with canvas-generated soft noise textures, rotating and scaling over life; additive for fire/sparks, normal blending for smoke.
- Water: three Water.js with procedural normals; wet ground = low roughness + PMREM env + fake light streak planes.
- Crowds/forests/cities: InstancedMesh with per-instance colour and slight scale/rotation jitter.
- Human figures: capsule-based silhouettes are fine at distance; never show a crude figure in close-up.
- Real archive photos/film intercut with 3D, labelled; 3D recreations labelled "3D RECREATION".

## Lessons so far
- Bright white objects (Orion capsule, flood-lit towers) blow out under bloom: lower sun to ~1.5, bloom strength 0.55-0.8, threshold 0.88-0.92, use off-white base colours (#9ea2a6) with roughness 0.6+.
- AfterimagePass makes stills misleading (old frames ghost in): render.py sets window.STILL=1 for stills; set damp=0 when STILL.
- Camera on a moving deck must move with the deck (compute camera from the object's pose), or it ends up floating outside.
- Huge additive sprites close to camera (lamp halos) flood the frame: keep halo size small (~13) and test a close still.
- Never grow a THREE.Line with setFromPoints after first use; preallocate a BufferAttribute and use setDrawRange.
- Crater/rock bump textures: soft radial gradients + a light blur; hard rings look like a target pattern.
- Flood/spot lights at night: ~750-2600 intensity at 400 m; higher values make white blobs on near surfaces.
- Thin objects (bridges, cables) vanish in wide side shots: shoot from above or along their length, add a guide line if scale matters (label exaggeration).
- (SUPERSEDED 1 Jan 2027) The ~4.5 Mbps + hqdn3d encode made every post blurry; Instagram/YouTube/Facebook then re-compress it again. Use the README's FINAL ENCODE (CRF 17, up to 16 Mbps, light unsharp, no denoise) and PNG frame capture.
- Sharpness killers to avoid: film grain above 0.025 (platforms turn grain into mush), AfterimagePass damp above 0.15 (smears every frame), depth of field on wide shots (use only on close-ups, aperture <= 0.0008), haze so thick the hero loses edges, whole-frame chromatic aberration above 0.0007. The hero and the captions must be tack-sharp in every shot; check a 100% crop of a still before the full render.
- Render cost is ~1.3 s/frame at 1080x1920 on 2 CPU cores; the Water reflector and Reflector double the cost, so use them only where they show.
- (31 Dec, Jantar Mantar sundial) Engraved scales/text on a non-square UV band: the quadrant band was 23.6 m x 3.2 m on an 8192x512 canvas, so glyphs came out 2.2x too tall; draw text with g.scale(pxPerM_u/pxPerM_v, 1). Ticks thinner than ~5 px vanish after mipmapping in macro shots: use >=5 px ticks plus full-width minute lines at ~55% alpha, and anisotropy 8.
- (31 Dec) Macro shadow shots: tighten the DirectionalLight shadow frustum around the focus point for each shot (+-2.5..7 m on a 4096 map = 1-3 mm texels; radius 5, blurSamples 16). With a +-70 m frustum the shadow edge stair-stepped. Camera 1-2 m off the surface looking down ~45 deg at the boundary reads as "shadow on a scale"; a grazing 0.4 m view showed only blur and one tick.
- (31 Dec) Objects that only one scene shows (e.g. a glowing axis beam) leaked into later scenes because only that scene set .visible: reset scene-only objects at the top of render3D. A huge anamorphic streak sprite (5200x70) read as a purple wedge; keep <=4200x22, opacity <=.3, and only with the sun in frame. Dust motes in wide shots read as snow: use them only in close-ups (size .01-.03).
- (31 Dec) New reusable post: tools/cine3d/lib/godrays_dof.js (screen-space god-ray ShaderPass + BokehPass helper with rack focus). Silhouette shots: place the camera opposite the sun's horizontal direction so the sun sits just above the hero's top (god rays thr .7, str 2.8).
- (31 Dec, Mochi & Crew "Tik") PMREM env scenes: never put a ShaderMaterial whose vertex shader does normalize(position) on a CircleGeometry (centre vertex = 0,0,0 -> NaN). One NaN in the env map turned every frame fully black with no console error; bisect by setting S.environment=null.
- (31 Dec) Vertical 1080x1920 framing: horizontal view = 0.56 x vertical, so a 4-unit character close-up needs ~9-10 m camera distance at fov 30 (a 1.6-unit guest ~5 m). Characters looking at a target behind them show their backs: clamp the facing yaw toward camera (face(..., k=.6) with +-0.95 rad clamp).
- (31 Dec) A small PointLight 0.5 m in front of a glowing (emissive) face blows it into a white blob under bloom; keep emissive <= .15 and put the "glow" light ~1.5 m in front and above.
- (31 Dec eve, DBO C-130J) lib/godrays_dof.js crashed ShaderPass ("property.clone is not a function") because the sun uniform was a plain {x,y,isVector2} object; it is now a real THREE.Vector2 — update it with `.value.set(x,y)`, never by assigning an object.
- (31 Dec eve) Lathe nacelles/spinners rendered inside-out (open black barrels, hollow cones in side views). Fastest fix: side:DoubleSide on lathe materials (or reverse the profile order). Check a front AND a side still of every lathe part.
- (31 Dec eve) `mesh.rotation.x` on a mesh whose geometry was already translated swings it around the parent origin (a fin stripe became a 10 m black pole under the plane). Rotate the geometry first, then translate it. Same trap: an aircraft's spinning props as solid black blades read as a frozen "X" — show running props as a faint disc (opacity ~.6) + blades at opacity ~.28 with depthWrite off.
- (31 Dec eve) Smoke/dust sprites built from many small radial gradients show polka-dot blobs when large; build the sprite from per-pixel fbm noise x soft radial falloff (256 px). Dark dust in front of a bright sky reads as dirty smudges: keep dust light (.7+ grey) and skip it in shots where the sky is behind it.
- (31 Dec eve) Wide aerial shot aimed at a far point lost the plane out of the 0.56-wide portrait frame: aim the camera ~60-150 m ahead of the hero, not at the horizon. Backlit hook (sun ~7 deg off the camera axis behind the hero) gives a free silhouette + god rays.
- (1 Jan 2027, Hudson A320) Instanced box cities looked like "toy cubes on a brown floor" from 800 m up. Fix that worked: a 400 m ground tile painted as rooftops (two rows of attached houses per 182x68 m block, backyards, street trees) AND 3D row-house strips placed on exactly that grid (only within ~2.5 km of the camera paths, coarse elsewhere), setback crowns on anything > 45 m, plus more haze (FogExp2 .00015). Window facades must come from world-space UVs (lib/city_facade.js); stretched box UVs give 30 m windows.
- (1 Jan) High aerial shots (camera 5-10 km up) showed water z-fighting through land 1.5 m above it: let the near plane scale with altitude (near = min(max(3, camY*.2), dist*.02)). City lights from that height: additive Points with a HARD-core dot (solid to 35% radius), size ~60; the usual soft DOT texture falls below one pixel and vanishes, and lit windows alias into noise (turn them down to .2).
- (1 Jan) Particles attached to a child (engine fire in nacelle space) rendered at the previous frame's pose (from another scene in stills!) because only the child's updateMatrixWorld() ran after the parent moved: call root.updateMatrixWorld(true) first. Birds/flocks: place them in CAMERA space after look() (cam.position + forward*80 + up*9), view from slightly below so the wing planform shows; at 25-35 m they read as blobs, at ~80 m as clean silhouettes.
- (1 Jan 2027, Mochi & Crew "Golden Apple") Anything toggled by shot index (e.g. `lake.visible = shotIdx === 8`) must be set AFTER camera(t) in frame(); before it, the value is from the previous frame, so stills (and the first frame of each shot) silently hid the Reflector lake. Reflector lake cost: hide the 26k grass InstancedMesh inside a wrapped lake.onBeforeRender, and only enable the lake in shots that see it.
- (1 Jan) Vertical close-ups of the Mochi cast: a 30-34 deg fov at 7-8 units still fills the frame with one head (the 0.56 horizontal factor); mediums need 10-11.5 units, and check every camera line against every character position (several first-pass shots were blocked by another character's head in the foreground).
- (1 Jan) Blobby icosahedron canopies read as "green toy lumps": instancing ~240 alpha-tested leaf-spray cards (canvas twig with 16 leaves) along canopy vertex normals per tree (1500 on the hero tree) gives real leafy silhouettes for ~20k quads. An emissive belly/face above ~.5 intensity blows out to a white blob under bloom; keep it <= .45 with a 5-intensity point light 1.6 units in front.

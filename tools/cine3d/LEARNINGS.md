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
- Encode finals at ~4.5 Mbps (about 30 MB per 50 s): 150 MB files could not be downloaded by Nancy and break GitHub (>100 MB).
- Render cost is ~1.3 s/frame at 1080x1920 on 2 CPU cores; the Water reflector and Reflector double the cost, so use them only where they show.

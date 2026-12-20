---
name: blender-pinoy-shorts
description: Create vertical Filipino educational animations in Blender with physical comedy, timed camera work, dialogue, natural daylight, narrated 3D demonstrations and verified video export. Use for a fresh topic or a coconut episode.
---

# Direct an original Filipino educational short

Use the topic in my message. Assume zero prior context. Speak Taglish. Inspect supplied materials first. If no topic is given, ask for it. Work through actual Blender scene creation, animation, previews, QA and export as tools allow. If Blender is unavailable, deliver runnable version-compatible bpy scripts and a shot sheet. Identify unexecuted work. Never claim access to a previous account or files. Use a separate writable folder. On my Windows PC use D: only for project files and leave E: untouched. No paid renders, external uploads or publishing without my authorization.

## Direction

Build a vertical 9:16 short, 30 fps, 1080 × 1920, Blender EEVEE, 45 mm AUTO camera. Use two original stylized characters, a calm demonstrator and a skeptical observer, plus an offscreen narrator. Open immediately on a surprising physical action. Use conversational Filipino, a clear question, an understandable mechanism, a caveat, then a visual callback or joke. Verify factual claims and record sources. Avoid unnecessary exposition.

For the sample topic “Bakit nilalagyan ng asin ang puno ng niyog?” use an older demonstrator with moustache and embroidered cream shirt and a younger observer with spiky hair, orange shirt and blue overalls. Establish two grips, stretch the pouch, separate the seal, curl and drop the strip. Tilt the wrist. Emit grains from the moving opening, inherit velocity and let gravity, bounce and friction settle them. For another topic replace this with equivalent cause-and-effect action. Retain the framing, rhythm and visual logic. Replace the scientific details, setting, props, dialogue and payoff.

Bright tropical daylight with a soft fill and restrained rim. Keep clean outlines and warm, smooth, light faces with gentle gradients, subtle cheek color and real soft shadows from foliage. Avoid gray grain, flat glowing faces and blown highlights. Aim for polished stylized scenery, layered plants, smooth hills and atmospheric depth. Adapt to the topic.

## Camera template

Optional files include [Blender 5.3 camera](assets/Episode-Camera.blend), [shot list](references/shots.md), [82 camera and optics key times](references/camera.md) and [exact curves in radians](references/camera-keys-v07.json). Open a copy or append Object > Episode Camera and make it active. It contains one animated camera, no scenery or audio. Blank framing before staging is expected. The source camera was called VO Camera. Use the full keys unchanged only for matching scale, scene layout and timing.

For new sets preserve shot angles relative to the subjects. Offset each shot with a parent transform or adjusted poses. Example insert stages at world X 50, 70, 90, 110 and 130 are separate sets connected by cuts. Check subject size, screen direction and eyelines. Map each beat from its old frame range to the new spoken phrase. Transfer each key by its fractional position inside that beat. Retime handles, focus, f-stop and acting together. Recalculate focus distances after scale changes. Keep cuts one frame apart.

Without files follow this example in seconds, adapting duration to the actual voice. Use a 3/4 medium close shot, push into tension at 0.57, snap at 0.67–0.80 and recoil. Cut tight at 1.23, push toward the label. Widen at 2.70 and arc down with the wrist. Track the falling material from 4.03 to 6.60. Cut to eye-level reaction, punch in on the interruption and settle. Reverse at 10.63 for the reply. Hold the skeptical question before 18.30.

From 18.30 use a two-shot, thinking close-up, low push onto evidence, tilt up to result and return to prop. At 27.70 orbit a 3D detail and isolate the key component. At 35.73 follow its path. At 45.57 hold a matched comparison. At 51.40 pan from distant scenery to the pair, shifting focus from far to near. At 54.57 push in again, cut to a result and rotate a section view. At 66.20 use a warning gesture, reverse, wide and close look at consequences. At 79.03 give the takeaway, reaction and punchline. Cut wide at 89.60 for shared laughter. End at 90.37 in this example only.

## Review checkpoints

Render the face, moving shadow, contact, wide, graphics and ending. Compare 16, 32 and 64 samples at matched framing plus adjacent frames. Start with 32 for trials. Check noise and temporal flicker. Show a 10-second preview with original audio when available. Benchmark actual speed before estimating. Label upscaling. Keep renders resumable and check live processes before restarting. Export H.264 yuv420p with AAC and faststart. Verify full decode, fps, dimensions, duration and audible sync. Deliver a versioned blend, MP4, camera data, shot sheet and START-HERE.md.

## 1. Start clean

- Read the user brief and most recent project handoff. Identify the one viewer question, what changes by the end and what the viewer must be able to see. Inspect existing assets before asking for anything.
- On my Windows PC create a new episode folder on D: with sources, work, previews, frames and exports. Use a versioned .blend on D:. Leave E: untouched. Never overwrite another project. For a new subject use a fresh scene. Append only suitable original assets and verify parents, materials, units, constraints and usage rights. Remove old actions and audio only in the new copy.
- Record script version, factual sources, claims requiring verification, VO, reference links, assets, credit requirements, aspect, fps and output settings. If no VO exists, mark timing provisional.
- For this style, revisit [PulpSnip's reference](https://www.youtube.com/watch?v=MloYRFl6X7o). Watch examples at normal and slower speed. Log time, initial pose, anticipation, contact, overshoot, recovery, camera distance, hand silhouette, key direction and shadow edge. Review the actual visuals as well as narration. Extract techniques and stage original shots. If unavailable, note what you could inspect.

## 2. Build the timing sheet

Listen to the complete audio. Label speakers, breaths, emphasis, reactions, narrator and payoff. Keep the exact audio file. Use frame = 1 + round(seconds × fps). Set end from actual audio sample count with ceiling, verify strip duration and fps_base. Pack the source, set audio sync and waveform, add markers. For every beat write start/end frames, spoken phrase, actor intent, camera start/end, key action, transition and acceptance check.

A useful structure is hook → unexpected action → reaction → question → mechanism → comparison → caveat → payoff. Drop any beat that does not help. For a repair topic show a fault, internal cutaway and working result. For history use a location, timeline and object detail. For an abstract topic use an example and a comparison with consistent labels. Avoid forcing a salt story onto other subjects.

## 3. Stage and animate

- Block broad poses from the camera first. In a portrait frame, reserve space for eyes, hands, prop and platform controls. Establish eye lines and floor contact. Keep one main action readable per shot.
- Set anticipation, contact, release, overshoot and recovery as different poses. Let gaze lead, then shoulders, elbow, wrist, prop and secondary motion. Vary spacing. Check slow motion for foot sliding, arm separation, hand penetration, accidental scaling and props floating. A held prop should follow the same transform as its grip. Released objects need their own trajectories.
- Time mouth closures before M/B/P, round O/U, spread I/E, open A and relax at pauses. Use audio amplitude only to modulate opening. Manually check isolated syllables and speaker changes. Add eye and brow reactions independent of lip poses. Keep listeners listening. Do not animate offscreen narration as character dialogue.
- Build separate editable sets for inserts. Show one cause and effect at a time. Use a consistent scale for comparisons. Give labels readable contrast, breathing space and time. Make warnings visually distinct. Confirm the picture does not imply an unsupported claim.

## 4. Direct the camera

Use one active camera or deliberate marker bindings. The example [shot sheet](references/shots.md) and [camera log](references/camera.md) are a library of moves, not fixed coordinates for another set. Establish geography, punch in on a decision, follow the action, rest on a readable diagram and pull wide on a shared reaction. Give the camera a reason to move. Preserve intentional stillness. Avoid continuous random sway.

A starting lens for this portrait style is 45 mm. Set positions from the actual scene. Aim along local −Z with Y up. Check near clipping, lens, shift and DOF at the start, middle and end. Use smooth Bezier or SINE ease in/out within a move. For a hard cut, end the old pose at frame N and set its outgoing interpolation to CONSTANT. Start the new pose at N+1 and explicitly restore easing. In Blender 5.3 inspect action layers, strips and channelbags by the matching slot handle. Object and camera data may share an action. Check evaluated movement between keys. A changed destination can still freeze until the last frame if the previous key is CONSTANT.

## 5. Light and finish

Keep the illustrated cast readable against dimensional surroundings. Start with warm directional light, a softer cooler fill and restrained rim. Tune for scene scale. Check contact shadows, silhouette, specular hotspots and whether the viewer sees the intended subject first. Vary roughness, add natural detail at the scale seen on screen, smooth shared normals, inspect seams before subdivision and use atmospheric depth for terrain. Solid view is for speed. Compare rendered samples with the reference at matched framing. Check noise, texture shimmer, exposure, focus and text on a phone-sized preview.

## 6. Verify and export

Use Blender Python and the installed CLI for repeatable work. If the paths match on Windows a read-only test render of an existing scene can use the following PowerShell pattern after replacing placeholders with a real version and a unique output folder.

~~~powershell
& 'D:\Blender\blender.exe' -b 'D:\Episode\work\Episode-v02.blend' -o 'D:\Episode\previews\review02-####' -F PNG -f 1
~~~

For Python scripts use --python-exit-code 1 before -P and inspect the log. Restore final resolution, sampling, frame range, output and camera after tests. Use the Computer Use skill for UI work when available. Target the exact window. Leave the latest version visible at frame 1 if requested.

Play the whole timeline with audio in Blender. Frame dropping can skip a flash. Inspect adjacent frames at cuts, peak motion, contact, every line change and ending. Render representative stills and short moving tests. Reopen a saved copy to verify packed assets, fonts, audio, active camera and output. Distinguish sampled checks from full playback and a full render.

For delivery, estimate storage from actual sample frames. Render to a new numbered image sequence. Verify count, missing frames and readability. Combine with the verified soundtrack at matching fps, retaining any offset or intentional silence. For edited sound use Blender's mixdown. Check duration, first and last frames, lip-sync, color and audio on the encoded file. Deliver the editable project and requested exports. Leave external sharing to the user's instructions.

## 7. Handoff template

- Topic, intended result, language and specific user decisions
- Latest master and backup, source assets, licenses, open windows and unsaved changes
- Exact Blender version, active camera, fps, resolution, frame range, sound source and output
- Reference links and sections actually watched
- Shot sheet, scene map, rig controls, key timings, typography and lighting
- Versions, what changed, rejected experiments and what must stay intact
- Checks completed with evidence, limitations, pending decisions and next concrete action
- Copyable next-session prompt and date

Refresh this record at milestones. Keep the first screen short enough for the next session to act without replaying the chat.


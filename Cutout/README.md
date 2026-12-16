# Last Snack V2 — 2.5D cutout edition

**Start with StyleStudy.pdf.** Pages 1–3 compare the head, proportions, motion and blink. Pages 4–6 explain depth, architecture, surface detail, props and lighting. Page 7 indexes the cast. Pages 8 and 9 pair facial cues and set details with crops from the uploaded reference.

This version uses the comparison panel labeled “RICK’S CLIPS” for observation. Its exact production method is unknown. The measurements on pages 1–4 are estimates from an approximately leveled crop of the 30 fps upload. They describe specific shots. The station, animation and code here are original. The reference crops in Comparison.png and StyleStudy.pdf are for study. They do not appear in the movie.

## See how it works

Open CharacterStudio.html in a modern WebGL 2 browser. It is self-contained.

- **Characters** shows both actors. Select Kit or Pip, then choose one of 18 poses. Drag horizontally or move the separation slider to inspect the flat layers. Front view resets the angle and separation. PNG export includes transparency.
- **Station in 3D** shows the geometry at frame 125. Try Valley only, then turn on Arcade, Platform, Dispenser, Kit and Foliage. Orbit horizontally or select Overhead to see the space between the elements. The browser preview simplifies materials and lighting. Its camera moves around a frozen actor, exposing the narrow edge. In the movie, the actor turns with the camera.
- **assets/Cast.blend** provides both editable actors. The timeline cycles through the drawings every 12 frames. The mesh hierarchy uses separate face, gaze, head, body and stroke groups. Each face group is visible at scale one, hidden at zero. The planar art is intended for front views, with slight rotation or tilt. For a full profile or back shot draw a separate silhouette.
- **LastSnack.blend** contains the animated scene, nine camera markers, and the packed stereo mix. Open in Blender 5.3.1 or a compatible newer version. Start with the solid camera view using flat lighting and material colors. The final look uses a custom OpenGL renderer for shading, contact darkening, shadows, fine textures, depth blur, clouds and bloom. Rendering with Blender's default settings will look different. Captions are added after rendering.
- **assets/Kit.glb and assets/Pip.glb** each have a single 9-second Faces clip with 18 stepped poses. In Three.js, load the GLB in a lit scene with a front camera on positive Z, start the clip with an AnimationMixer, then call mixer.setTime(index * 0.5) to select a zero-based pose index. Leave the mixer paused there for a still pose. These files contain the expression cycle. The body performance is in the movie project.

## Files for editing

LastSnack.mp4 includes English synthetic voices, original sound effects, music and burned English captions. CleanPicture.mp4 is the silent picture without captions. Import it with audio/Stereo.wav or the separate Dialogue, Foley and Score tracks, starting at zero. Stems are pre-mix. LastSnack.srt has the caption text and timing.

The script and audio are carried over from V1 so the visual treatments can be compared with the same timing. The English lines were synthesized with kokoro-onnx 0.6.1, voices am_michael and am_fenrir, using the [Kokoro ONNX model](https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX). Five line WAVs are included, without model weights. The HTML embeds the Three.js license.

## Where to change things

| File | Role |
|---|---|
| source/build.py | Blender scene, geometry utilities, lights, camera and save routines |
| source/paper.py | Cut silhouettes, ink ribbons, hats, hair, costumes, expression drawings, pose and joint functions |
| source/station.py | Hills, fence, masonry, arcade, paving, benches, grass, trees and signs |
| source/story.py | Dispenser, coil, packet, coin, acting keys and shot framing |
| source/render.py | Headless rendering and cast geometry export |
| source/exhibit.py | Groups the frozen set geometry for the viewer |
| source/export.py | Exports independent GLBs with stepped animation |
| source/sound.py | Builds the soundtrack, SRT and ASS captions |
| source/viewer.js, viewer.html, pack.mjs | Interface, Three.js display and offline build |

In paper.py the contour drawings use millimeters, with X across and Z up. Depth is separated on Y. The motion keys in story.py use Blender units. The character root follows camera azimuth. Head pitch and yaw cues slide the gaze group over the face, while roll tilts the cutout. Arms and legs use twelve small flat strips per limb. Modify the control points and run the bake to regenerate the strokes. For a manual edit keep shoulder, elbow and wrist motion connected.

The set has fixed light bounds and some position-specific shading. Move the contact darkening in render.py if you change the set layout. To change the runtime, update scene frame_end in build.py, the shot and bake ranges in story.py, the frame range in render.py and the audio duration and cues in sound.py. For a different cast size or pose count, adjust the viewer, GLB export and the camera framing for asset renders.

## Rebuild

Run in a copy of this directory. Generated files with existing names will be replaced. The tested setup used Linux, Python 3.13, Blender Foundation bpy 5.3.1, Mesa EGL with llvmpipe, FFmpeg 7.1.5 with libx264 and libass, and the Open Sans ExtraBold font.

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r source/requirements.txt
python source/build.py cast
python source/render.py cast
python source/export.py
python source/sound.py
python source/build.py
W=360 OUT=tests python source/render.py 1 60 78 125 155 196 248 278 305
python source/render.py
bash source/encode.sh
ffmpeg -framerate 24 -i frames/%04d.png -vf 'scale=out_color_matrix=bt709,format=yuv420p' -colorspace bt709 -c:v libx264 -preset veryfast -crf 17 -movflags +faststart CleanPicture.mp4
```

The optional viewer rebuild generates intermediate JSON files. The distributed HTML has everything embedded.

```bash
python source/render.py cast web
python source/render.py exhibit
npm install --prefix source three@0.187.0 esbuild@0.28.2
node source/pack.mjs
```

For a new episode, start with the short workflow in SKILL.md. This pack is local and has not been published.

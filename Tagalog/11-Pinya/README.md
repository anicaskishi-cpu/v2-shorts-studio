# Bakit pinuputol ang ulo ng pinya?

[Full video](../Masters/Pinya.mp4) · [Blender project](Pinya.blend) · [Tagalog captions](Pinya.srt)

Mang Daks cuts and catches the crown. Mang Jose wants to know what happens to the fruit. The demonstration goes from removing the pulp and lower leaves to a soil cross section, growth, flowering and fruit. Jose tries planting the whole pineapple. The original recording ends on “Baka mabulok lang ’yan!”

## Editing

Open Pinya.blend with Blender 5.3. The scene has a single animated 32 mm camera, timeline markers, embedded sprite sheets, the packed stereo mix, geometry and editable object motion. The camera is sampled every frame. Most prop and limb animation is sampled every fifth frame with finer sampling at the cut and the shovel gag. The plants and timing demonstrate the sequence in compressed time.

For the delivered look, use build.py and the shader and post files. The native Blender scene is the blocking and animation project. The custom EGL pass supplies wind, shadows, day cycle, reflective shading on the drawn beans, edge treatment and depth of field. The script renders the 3D transforms directly at 60 fps. FFmpeg adds the typography. Native Cycles will look different.

## Rebuild

Use the project directory on Linux with enough free space under /dev/shm. Install FFmpeg with libass, Open Sans ExtraBold, Python with SciPy, Pillow and NumPy, and a Python environment with bpy 5.3, Pillow, NumPy, ModernGL and EGL. Point B to the latter Python executable.

    export B=/workspace/scratch/lab/venv/bin/python
    bash audio.sh
    "$B" build.py
    bash assemble.sh
    python check.py
    "$B" bake.py

For a quick frame test run W=360 "$B" build.py 0 98 476 2410 3040 4211. This writes JPEGs under /tmp. The final output uses 1080 by 1920, 60 fps and 4409 frames. Use Git LFS for the master and the Blender project.

## Sound and captions

The uploaded voice.mp3 stays intact. sound.py adds original effects and audio.sh measures and normalizes the mix. There is no music bed. Edit cues to update the timing and rebuild Pinya.srt. Speaker time ranges are in person(). Mouth poses are approximations using voice energy, text timing and the closest available drawing. The original 92 drawings used in this take are listed in drawings.txt. Additional expressions may need additional PNGs from the V2 library. labels.ass contains three separate teaching labels.

check.py decodes the video, checks stream lengths and image content, compares audio, and makes review sheets in /tmp/pfinal.jpg and /tmp/pcaptions.png.

[Pinya Reels cover](Pinya-Thumbnail.png) is a glossy edit based on frame 302. For the next character pass, check torso clearance at both table edges and the planter. Test separate rounded head and torso geometry with drawn expressions that follow the head turn.

## Rounded bean pass • V3

[12-second camera test](Pinya-V3-Preview.mp4) · [Full animated scene](Pinya-V3.blend)

Keep the existing environment, camera path and post treatment. The V3 variant reuses the original Pinya source unchanged and overrides the character pass. Each head and torso is a separate closed mesh with elliptical cross sections. The original frontal and three-quarter illustrations are mapped onto these surfaces. Local rotation around the center of the head gives the nose, eyes, mouth and mustache depth as a group. The facial features are drawn together. Use a new atlas for reverse views. This version is built for the existing frontal camera arc.

The shader computes view-dependent highlights and soft ground and furniture shading. Body movement is constrained in the planter/table corridor, and Daks raises his elbow and free hand above the tabletop. verify_clearance.py checks the horizontal separation between the torso mesh vertices and those two obstacles at each frame. It does not certify fingers, tools or all possible collisions. Recalculate the constraints for new scenery.

Run bash audio.sh first. The original build.py, assets and shader are required alongside the new files.

    "$B" verify_clearance.py
    "$B" bake_rounded.py
    "$B" rounded.py
    bash preview.sh

The default render is 720 frames starting at zero. Use FRAMES=4409 for a complete raw take in /dev/shm/bean3.mp4 and remove the 12-second trim and fade from a copy of preview.sh when assembling a full-length release. Use a new filename to keep the original master safe. The Blender scene includes the complete timeline. Custom GLSL highlights, post effects and FFmpeg captions appear in the MP4.

## V4

[Camera test](Pinya-V4-Preview.mp4) · [Full Blender timeline](Pinya-V4.blend)

Use V4 for new shots. V3 projected the same ink onto both sides of a closed mesh. Viewed obliquely the rear copy could become visible. In V4 one open surface joins the curved head and shirt, with a single UV projection, unique X/Z samples and no reverse layer. The root yaws towards the moving camera while the original poses, gaze and gestures remain. The camera itself and the farm are unchanged.

Adjust the Expression stretch shape key on each character. The weighted deformation affects the existing drawn eyes and mouth most strongly, tapering towards the outline. Expressions use the original drawing atlas. New camera paths need a rebuild to update the baked heading. Use the existing Pinya environment and dependencies. Run these commands in this directory after bash audio.sh.

    "$B" check4.py
    "$B" bake4.py
    "$B" curved.py
    bash preview4.sh

The preview contains the first 720 frames. Set FRAMES=4409 for a full raw render, then adapt the preview duration and fade before encoding to a separate filename. The native scene has the complete 4409-frame timeline and packed audio. The custom surface reflections, tone mapping and captions come from the rendering and encoding scripts. The clearance check covers the barong against the planter and table only.

## V5

[12-second preview](Pinya-V5-Preview.mp4) · [Blender 5.3 scene](Pinya-V5-Test.blend)

Test of the first 720 frames only. The original Pinya camera, landscape, narration and captions are retained. The two leads have smooth closed heads and clothed torsos. Independent local head turns, side tufts, sculpted spikes, ears, buttons and belt details supply depth. The ink mask uses local front orientation and a soft central window so only the front of the head receives the drawn features. The original V2 expression art, speech cues and estimated mouth swaps remain in use. This take is a style test awaiting review.

Use the dependencies listed above, run bash audio.sh, then run these in the Pinya folder.

    "$B" check5.py
    "$B" bake5.py
    "$B" solid.py
    bash preview5.sh

The Blender file includes packed drawings and a 12-second sound clip. Its native lighting, material masks and frame sampling approximate the final render. The video uses solid.glsl, the existing post pass, and burned-in captions from preview5.sh. check5.py tests closed topology and barong clearance against the table and planting bed. It does not check every interaction with limbs or tools.

## V6

[Glossy 2.5D preview](Pinya-V6-Preview.mp4) · [12-second Blender scene](Pinya-V6-Gloss.blend)

The creator prefers the illustrated characters with a sense of volume. Use the original art and a single curved surface per actor. Keep the 3D surroundings and props. The V5 solid character experiment is archived.

gloss.py uses the V4 camera follow and facial stretch. gloss.glsl shades the original illustration with a rounded lighting gradient, cool reflected edge, warm light, chin shadow and a moving specular stripe. The central facial features shift slightly with the view. Keep dark outlines readable and keep the artwork off the back. The first 720 frames use the Pinya dialogue, 32 mm camera, farm and white captions. The pineapple stays a little farther from the face in the final beat.

Run bash audio.sh and use the same dependencies as the original.

    "$B" check6.py
    "$B" bake6.py
    "$B" gloss.py
    bash preview6.sh

The native scene has packed drawings and audio, custom normals, coat and keyframed expressions. The exact highlight, view-linked texture motion, grading and white subtitles are part of the scripted MP4 pass. The clearance test covers the barong vs the table and planting bed only.

## V8

Silent 12 s turntable in the Pinya clearing. Compare frames 1, 181, 361 and 541. A single camera travels around both characters. Actors stand diagonally, so each profile is visible. Expect brief foreground occlusion during the two raised crossings. The table and fruit have been restaged off-axis. Hills and crops extend behind the old camera.

Each actor uses one open convex card for head and torso. turns.py draws the direction-dependent ink features, hairline, shirt and back details based on each actor's own bearing. Limbs remain spatial. These are new procedural drawings for the turnaround study. Speech shapes and the scripted V7 business are deliberately excluded.

Run orbit.py with the Pinya bpy environment then bash finish8.sh for the GL preview and four-view sheet. Run bake8.py for the native Blender timeline. As with V7, the packed atlas is a lighter texture preview and the native lights differ from gloss.glsl. Keep the atlas offsets on integer frames. Changing the camera path requires rebaking the view-dependent drawings.

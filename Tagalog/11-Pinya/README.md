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

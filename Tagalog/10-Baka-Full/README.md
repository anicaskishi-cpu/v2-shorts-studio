# Sungay • 85.5 second V2 bean edit

One 32 mm camera. 5,130 frames at 60 fps. Vertical 1080×1920. The full recording ends with the kick punchline. Keep the previous 15s take intact.

## Edit

Open Sungay-BeanFull.blend in Blender 5.3 with the camera view selected. It contains the packed audio, horn meshes, keyframes and bean sprite atlases. This is the editable blocking version. The exact MP4 uses the scripts for the animated shading, coat markings, anatomy layers, depth blur, reflections, titles and subtitles. Voice cues and energy drive the closest available mouth drawings. A few secondary movements, such as hoof action, are stylized.

## Reproduction

Run in this directory with bpy 5.3, Pillow, NumPy and ModernGL via EGL. Use FFmpeg with libass, Open Sans ExtraBold and SciPy. The V2 PNG drawings come from ../07-Niyog/faces and ../09-Niyog/stripped. The barong is projected from the existing tailored wardrobe. All renders use horn.py. Frame ranges are consecutive with no editorial transitions or repeated frames. Each pass loads the common scene plus objects needed for its range. The first two passes were built with shader1, which differs from shader only in the cutaway vessel pass.

    B=/workspace/scratch/lab/venv/bin/python
    bash audio.sh
    END=900 $B intro.py
    START=900 END=2850 $B firsthalf.py
    START=2850 END=5130 $B build.py
    bash assemble.sh
    python check.py

Keep temporary parts on /dev/shm. Run $B bake.py separately to rebuild the Blender copy. Captions come from Take.srt and cues. Labels are in labels.ass.

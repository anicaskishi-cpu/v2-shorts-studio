# Sungay • Take 01 • 0–8 s only

Approval test. The original 10-Baka directory is untouched. Camera moves to Daks and back at the audio cues 2.55 and 4.74s. Wait for approval before extending. Frame87 and Frame172 are hero stills, Frame235 and Frame302 are closer reactions.

The editable Blender 5.3 file has a single animated 32 mm camera, sampled animation, packed stereo mix and scene geometry. For the exact screen look use the script pipeline. Native viewport shading, outlines, cloth, cow markings, neck pose and post differ. Final screen rendering uses Blender meshes with custom GLSL shadow, depth edge, focus and blur passes. Solidify shells in Blender. Speech is envelope driven. The barong is rebuilt to fit the new capsule silhouette.

From this folder use bash audio.sh then /workspace/scratch/lab/venv/bin/python build.py then bash finish.sh. Run BAKE=1 /workspace/scratch/lab/venv/bin/python build.py to regenerate the Blender file. Requires NumPy, scipy for sound.py, ffmpeg, Open Sans ExtraBold and EGL, ModernGL, Pillow and bpy for build.py. The raw intermediate lives in /dev/shm/rawtake.mp4. No reference frames or sound are in the deliverable.

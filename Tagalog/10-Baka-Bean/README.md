# Sungay • V2 bean take • first 15 seconds

Current review scope ends at 15s. Keep previous masters and Take01. 1080x1920 at 60 fps, continuous 32 mm camera. Original recording, first 15 seconds. Bean drawings with reflections, projected original garment and articulated 3D limbs. See model.py for cow. The mouth timing combines estimated syllables, voice amplitude and the available expression poses.

Use bash audio.sh and /workspace/scratch/lab/venv/bin/python build.py followed by bash finish.sh and python check.py. Uses ../07-Niyog/faces and ../09-Niyog/stripped, scipy, numpy, pillow, bpy 5.3, moderngl EGL and ffmpeg. Optional cloth.py regenerates Barong.png from the approved fitted garment. bake.py writes the editable Blender copy. Packed sprite atlases use animated UV offsets. Native viewport and Cycles are approximations of the shader and post scripts used for the delivered movie. The MP4 includes captions and the final depth, reflection and blur passes.

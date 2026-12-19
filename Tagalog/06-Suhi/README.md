# Bakit pinuputol ang puno ng saging pagkatapos anihin?

Episode 06 uses only the replacement narration, Arcel – Casual Filipino Tech Vlogger (17_09_08). Keep the complete comment prompt, follow and farewell. The hook starts on the blade. The blow lands near 2.75 seconds and the plant falls by 4.63 seconds.

[Episode master](../Masters/Suhi-Full.mp4) · [Mobile](Preview.mp4) · [Captions](Suhi.srt)

## Production

Run from this folder in a complete checkout with bpy 5.3.1, Python 3.13, ModernGL with headless EGL, Pillow, NumPy and SciPy plus FFmpeg with libass and Open Sans Extrabold. The renderer loads Blender scene geometry, 3D bolo, V2 directional faces and the CC0 Poly Haven forest ground from 03-Kuwago. The Saging farm bed and subtitle style are from 01-Saging.

```sh
mkdir -p frames
python movie.py
bash export.sh
python verify.py
```

Suhi.blend is an editable fall study. Recreate with SAVE=1 python movie.py. The finished animation and cameras are driven by base.py, botany.py and story.py using the earlier Blender assets. F12 alone will not produce the full episode. Preview specific frames with W=360 DEST=frames python movie.py 0 83 139 in a separate scratch copy. The explainer uses simplified anatomy and compressed growth time. Dialogue poses and caption timing are approximate.

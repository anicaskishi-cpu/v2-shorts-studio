# Mama, May Oras Na Ako
10-minute Filipino story animatic for Sino Nag Tanong. Review for timing and performance. No public posting. Luz is Elena, Rafi is Miguel. 12 animated frames per second, curved illustrated heads in simple GL sets, amplitude/sample-based mouth changes. No full 3D rig or realistic body animation. Captions estimate phrase timing from edited lines. The 14:54 two-take source is condensed to 10:00.

Run in this folder on Linux with a writable /dev/shm. Inputs e.mp3 (Euna) and m.mp3 (Pochology) are the December 22 15:11 takes. Use the sibling Singsing-Ep03/instrumental.m4a from the user's 2026-12-21 16-18-53.mp4. No other score is in the release. No copyright clearance is implied.

    ln -sf ../Singsing-Ep03/instrumental.m4a music.m4a
    python mix.py
    bash finish.sh
    python subs.py
    python tex.py
    python film.py
    bash render.sh

Use NumPy, SciPy, Pillow, ModernGL with EGL, librsvg2, Cairo, Open Sans ExtraBold and FFmpeg with libass. The edit file contains speaker (n for narrator), source in/out seconds, set, expression and caption text. The .g files are detected silence centers and lengths. Do not reuse for other takes. Output Mama-Review.mp4 is upscaled from 960x540 to 1280x720. Check all lines manually before release, especially near cuts. Further work includes hand interaction with the collar, falls, detailed sets, age progression, and phoneme alignment.

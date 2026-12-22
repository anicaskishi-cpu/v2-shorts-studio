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

## Portrait revision
Use Mama-Vertical.mp4 for the current 9:16 direction. It renders at 1080×1920 with 30 unique time samples per second. Use the 16:9 version only as the reference audio source. The projected sets reuse defocused plates from 04-Singsing and Singsing-Ep03, physical foreground meshes, new foliage, and an adaptation of the Palay rim shader. The character geometry is 2.5D. The four open mouth textures and rest pose use audio energy, text vowel positions and estimated consonant closures. Some syllables may differ from the recording. The letter is read as voice-over.

Run after the previous audio setup (or reuse mouth.npy). Use the same Python dependencies as above. Run from Tagalog/Mama.

    ln -sf ../Masters/Mama-Review.mp4 Mama-Review.mp4
    python tex.py
    python acting.py
    python speech.py
    python vertical.py 3 45 165 265 399 492 592
    LP_NUM_THREADS=3 python vertical.py

Preview frames are /dev/shm/test*.jpg before captions. Output goes to /dev/shm/Mama-Vertical.mp4. Check stream lengths and FFmpeg exit code before copying. Keep the prior MP4 for audio and do not publish externally.

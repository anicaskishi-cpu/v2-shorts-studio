# Ang Siyam na Selyo • Part 5 • Ang Pagyukod ng Siyam na Grandmaster

Original Pochology December 23 take, full 550.53 seconds. The story resumes with the emperor announcement. Gabriel sees a fragment of his mother's soul and learns Pagbabalik ng Isang Libong Agos. Marco loses the power of the pills and returns to the fourth level. Sofia witnesses the grandmasters kneel. A ring reveals three red marks on the elder's palm. The third seal cracks. Gabriel asks whether he killed his mother. No answer yet.

## Build
Run in Tagalog/Singsing-Ep05 with ../Mama/{tex,speech}.py, ../../CastV2/source and ../Singsing-Ep03/instrumental.m4a. Python with SciPy, NumPy and Pillow for timing and texture generation, Cairo and librsvg installed, Open Sans ExtraBold, FFmpeg with libass and libx264. A ModernGL Python with EGL for film.py. Provide 2 GB of available scratch space on /dev/shm.

    mkdir -p /dev/shm/ep5
    python faces.py
    python align.py
    bash mix.sh
    W=270 python film.py 1 14 69 122 157 295 350 465 512 538 545
    LP_NUM_THREADS=3 W=1080 python film.py
    python verify.py /dev/shm/Gabriel-Ep05.mp4

The test images in /dev/shm/ep*.jpg exclude post-processing. Use a unique scratch location if any other render is active. Save the verified master to ../Masters/Gabriel-Ep05.mp4.

## Direction
The 3D world and 2.5D rig share depth testing and lighting. Reflected geometry is rendered to a reduced-resolution framebuffer. Ground shadows are stylized contact proxies. Procedural animation, no Blender bake. Character heads use the Episode 4 roster indices with separate mouth drawings. The cinematic beats are keyed for this one reading. Edit film.py for scene timing and staging. The script rows are scene code, speaker code (dash for narrator), Tagalog line. G Gabriel, I Isabella, A Marco, L mother, S Sofia, F father, D master. timing.srt is raw Whisper base Tagalog output used only for timing. Final.srt uses the intended script spelling. The vowel sequence is approximately aligned to the isolated voice and local peaks, not a phonetic transcript. Verify changes to the short interjections by ear. Do not ship timing.srt as captions.

The Episode 3 instrumental is crossfaded for the repeat at a fixed −13 dB with final fade and mix limiter. Rights have not been independently established. No external publishing.

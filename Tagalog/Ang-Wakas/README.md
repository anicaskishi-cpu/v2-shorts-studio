# Ang Wakas • Episodes 1–3

One continuous 1920×1080 film. Keep the portrait masters intact. The edit is in edit.py at 24 fps. Episode 2's question about the Manila job is inserted before Gabriel gets the call in Episode 1. The clip montage, teaser, repeated packing introduction, internal title cards, Episode 2 end card and repeated office line are removed. Preserve Isabella's final scene. Only the replacement instrumental.m4a is mixed, repeating with three-second equal-power crossfades. No episode soundtrack is baked into the animation.

## Rebuild

Use the checked-in widescreen backgrounds. To rebuild them, run sets.py, extra.py and gate.py with the studio Blender Python interpreter, sequentially. Run npm ci in ../04-Singsing if its modules are absent. Dependencies include NumPy, SciPy, FFmpeg with libass, Node and Open Sans ExtraBold. From here run

    mkdir -p /dev/shm/wide
    python edit.py
    python speech.py
    bash run.sh test
    bash run.sh

The renderer stages the film in /dev/shm/wide. Copy the verified file to ../Masters/Ang-Wakas.mp4. Keep cuts.json, audio and captions together. Lip timing is an estimate using the dry performances and script. The animation uses cutout characters composited over separately rendered Blender backgrounds. The camera changes in the finished film use animated 2.5D reframing.

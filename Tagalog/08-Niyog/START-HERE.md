# Bakit Nilalagyan ng Asin ang Puno ng Niyog? • V2

Use this separate project for the 92-second Niyog recut. The user stopped the Suhi project. Follow [the production guide](../../skills/filipino-shorts/FULL-SKILL-NEW-ACCOUNT.md) and preserve the original Saging colors. The camera archive was unavailable. These are original moves based on the written brief. No claim of matching the linked PulpSnip footage or a supplied Blender camera.

## Timeline and edit

The reuploaded Pochology MP3 matches episode 07 byte for byte. It runs 90.36 s from frame 1. See lines.txt for spoken cues and CAMERA.md for all 51 shots. Tino in cream pulls a seal, turns his wrist, pours and looks at Kanor in orange overalls. The ground shot follows salt, the wide rises to the canopy, Kanor recoils, and Tino answers. Show wilt, salt ions, root and water diagrams, matching angles for low and fuller yield, split coconut, warning and joke. The last follow and farewell are visual only. Salt quantity is illustrative. No dosage is prescribed. Consult a local agricultural adviser before application. Rights to music and voice should be confirmed for publishing.

Niyog-Camera.blend contains the editable 45 mm camera, markers, packed voice, V2 cards, orchard, arm and prop motion and diagram geometry. The camera is the full authored rig. The other transforms and facial swaps are sampled every four frames plus shot edges for blocking. It uses simplified materials. Final procedural sky, shaders, falling grains, captions and sound design are in the scripts. Final motion comes from Blender Python curves and ModernGL rasterization, with sharp focus throughout. The MP4 does not use Blender Cycles depth of field. Lip timing uses the earlier V2 sound analysis and speaker windows, not phoneme-by-phoneme annotation.

## Rebuild or resume

Use Blender Python 5.3.1 with ModernGL EGL, Pillow and NumPy. Set PY to that interpreter. Use Python with SciPy for the mix. Install FFmpeg with libass and Open Sans ExtraBold. Restore faces in ../07-Niyog following its README. Needs ../03-Kuwago/Bolo.blend, the CC0 Poly Haven ground, 01-Saging music and captions. Reuse is within this private workspace.

    mkdir -p tests segments
    python captions.py
    python mix.py
    W=360 "$PY" run.py 0 24 135 230 1034 1959 2759
    BUILD=1 W=360 "$PY" run.py
    "$PY" qa_blend.py
    END=300 "$PY" run.py
    sh export.sh 10
    "$PY" run.py
    sh export.sh

Edit direction.py to change the camera for both exports. Blender file edits are not imported automatically. Camera angles and movements are in radians and scene units, frames start at 1. camera-keys.json includes exact Blender handles. Rebuild in a new folder after editing. The render skips segments with the expected frame count. Move changed segments aside before resuming. Keep the existing master intact. Opening.mp4 is the ten-second native preview. Final outputs are ../Masters/Niyog-V2.mp4 and Preview.mp4.

## Milestones

Opening and camera export verified. The first blocking export had reversed visibility on facial cards. Repaired and checked the saved file at eight frames. Full master and preview verified at 2760 frames and 92 seconds. Explicit concat durations and packet timing preserve exact 30 fps. Caption mask checks passed at 181 samples.

## Segment timing correction

The first segment test exposed a local-clock caption reset. Use run.py with absolute PTS at the ASS filter and reset timestamps after burn-in. Run python check_captions.py ../Masters/Niyog-V2.mp4 to check decoded yellow glyphs against reference text masks every half second. Keep clean segments separate from older tests.

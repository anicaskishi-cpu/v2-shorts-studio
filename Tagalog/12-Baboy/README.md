# Bakit putol ang buntot ng baboy?

Mang Daks and Mang Jose, adobo take. 92.35 seconds. Use the supplied Pochology track including the spoken follow and farewell. No music. Seven animated stylized pigs, shade barn, movable view-dependent bean drawings and a single continuous camera. No surgical depiction. Subtitles in Baboy.srt, topic graphics and camera-tracked tail arrows in labels.ass.

The Pinya V8 turnaround drawing code is extended locally in turns.py with reaction and mouth shapes. Voice intensity and the approximate progress through each cue drive the lip animation. Pig and human motion is choreographed, not simulated. The synchronized render uses Blender Python scene construction with a custom OpenGL lighting pass, a native 864 x 1536 raster and 1080 x 1920 delivery at 60 fps.

In this directory use the Pinya bpy / ModernGL environment. Keep ../11-Pinya/build.py and acting.py. Run W=864 python studio.py, python pointers.py, bash finish.sh and python verify.py. For stills run W=432 python studio.py 0 2450 4876. check.py samples camera clearance. bake.py creates an optional editable /dev/shm/Baboy.blend animation with baked body transforms sampled every six frames, a simplified face atlas and the camera at 60 fps. Native shading differs, subtitles and audio are applied in finish.sh. The finished MP4 is in ../Masters.

## Baboy V2

Use ../Masters/Baboy-V2.mp4 for the retake. Preserve the first cut separately. Same farm, original Pinya expression drawings, faster camera travel with soft deceleration, opening jaw, extended tail, recoil, magnified skin and bacteria illustration. Single animated camera. Hand-keyed stylized contact and approximate speech. The diagram shows one possible route of infection. No additional speech.

Run W=864 python revise.py then python explain.py then bash final2.sh and python verify2.py. Copy /dev/shm/Baboy-V2.mp4 to ../Masters. check2.py samples camera proximity. V1 Blender bake files belong to the first cut only.

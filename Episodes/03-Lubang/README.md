# Lubang Island • Episode 03

[Captioned Short](Lubang.mp4) · [Phone preview](Preview.mp4) · [Clean edit](Clean.mp4) · [English SRT](Lubang.srt) · [Blender scene](Lubang.blend)

A 45-second English history Short told through objects and locations. The helmet, aircraft, hut, clock, launch and English documents are illustrative props. The shoreline is an imagined staging of Lubang. The words on the papers are paraphrases for the audience. The narration uses “29 years” as a rounded interval between the end of WWII in 1945 and the March 1974 surrender. It omits the harm caused to residents during the holdout. For publication, consider giving that context in the video description.

## Cut

| Time in seconds | Motion |
| --- | --- |
| 0–5.46 | Approach the helmet, isolate the star, then turn into a spinning clock. |
| 5.46–12.54 | Overhead orders, orbit at desk height, then bank toward the island. |
| 12.54–19.80 | Push into the order, pass the clock and radio, cut to a surrender notice. |
| 19.80–26.99 | Move past the helmet, track a plane, follow a falling leaflet and isolate the seal. |
| 26.99–32.60 | Rain and changing light, clock with year counter, return to the coast. |
| 32.60–39.78 | Track the boat, rise above the pier and settle over the final order. |
| 39.78–45 | Match the star and pull back to the helmet in the clearing. |

## Audio and export

The supplied Adam recording was 53.19 seconds. voice.py shortens 16 pauses and uses FFmpeg atempo at about 1.082×. Narration.wav contains the edited voice. Atmosphere.wav contains the synthesized music and sound design. Mix.wav is the combined master. Captions follow the English recording with the correct spelling of Hiroo Onoda. Lubang.ass includes animated date and location overlays. Lubang.srt is dialogue only. Do not load the SRT onto the captioned master.

Camera and prop keys are in the Blender 5.3.1 scene, with 25 timeline markers. The final lighting, materials, depth blur, rain and whip effects run through render.py in headless OpenGL. Native Blender renders will differ. The 540 × 960 scene render is preserved in Clean.mp4. Lubang.mp4 scales the scene to 720 × 1280 and renders the type at that size. All edits use 24 fps.

## Rebuild

Run in this directory in the full studio checkout. Use Python 3.13 with bpy 5.3.1, ModernGL with EGL, NumPy, SciPy, Pillow, FFmpeg with libass, Open Sans Extrabold and Bash. The build reuses Locations/source/build.py and the Cutout/source library. The supplied raw MP3 is unnecessary unless changing the voice edit.

~~~sh
python build.py
W=540 OUT=frames python render.py
python mix.py
ffmpeg -y -i /tmp/dialogue.wav -af loudnorm=I=-15:TP=-1.7:LRA=8 -ar 48000 Mix.wav
OUT=frames bash export.sh
~~~

Texture credits — Poly Haven [Forest Ground 04](https://polyhaven.com/a/forest_ground_04) and [Planks Brown 10](https://polyhaven.com/a/planks_brown_10), 1K diffuse maps under [CC0](https://polyhaven.com/license). No source video frames or reference soundtrack are included.

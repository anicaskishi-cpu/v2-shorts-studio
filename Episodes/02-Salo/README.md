# Salo! • Episode 02

A 13-second original gag outside Maya's panaderya. Nico stretches like a pro. Luz reads the pass better.

## Review and record

- Preview.mp4 is a small captioned 540 × 960 copy. Salo.mp4 is 1080 × 1920 at 24 fps. Salo-Clean.mp4 has the same music and effects without words.
- Voiceover.txt includes performance and timing cues. The cut has no spoken track. The timed captions are a proposed reading and can be adjusted to the creator's actual take.
- Save Voice-Booth.html to your computer, open it in Chrome and choose Watch guide. Record voice starts a three-second count after mic permission. Local recording mutes the guide. Save voice WAV before closing or retaking. It records one 13-second mono take. No network upload. If local mic permissions are unavailable, record separately on a phone.
- Music-FX.wav is the guide mix. Effects.wav and Score.wav are separate stereo stems. Keep the bite at frame 201 in the gap between lines.

## Timing map

Frame | Direction
---|---
1–14 | Tight tracking on the toss in Maya's palm
15–50 | Crane down from above her into a medium shot
51–67 | Whip right with directional streaks, settle on Nico
68–108 | Arc around his warm-up and cut to a quick push-in
109–148 | Wind-up and pass, camera tracks the spinning bun
149–172 | Eye-line cut and low-angle anticipation
173–195 | Slower apex with lateral parallax and Luz entering from camera right
196–205 | Tight interception with flash and crumb burst
206–235 | Cut across the action for the miss, landing and reverse whip
236–291 | Two chewing beats, hold, then lean in on the coffee question
292–312 | Dolly zoom on Nico's silent reaction

The uploaded tutorial's camera overview around 50–57 s and its subsequent whole-body acting samples informed the shot choices. This timing is original. No promo frames or audio appear in the movie.

## Edit and rebuild

Salo.blend contains the bakery, three V2 mesh cutout actors, the camera, animated limbs, facial swaps and bread. Scrub the camera markers. Camera cuts are keyed on successive frames. For the look in the video use render.py, which runs a custom ModernGL pass with shadows, motion graphics and blur. Blender F12 will shade the scene differently. Audio and captions are external.

From this folder in a working copy, with Python 3.13 and ../../Cutout/source/requirements.txt, Node, FFmpeg with libass and Open Sans ExtraBold installed, run the following. The scripts reuse original shared source and replace generated files.

```sh
python animate.py
python mix.py
export OUT=/tmp/salo-frames
python render.py
bash export.sh
node booth.cjs
```

The guide uses gesture and facial cues. Final speech animation, caption timing and mix are pending the recorded take.

## Tagalog performance edit

Paste ElevenLabs.txt into Eleven v3 for the requested performance cues. Voiceover.txt is a separate timing guide. Audio tags suggest delivery and do not enforce timecodes. If an automatic pause misses the crunch, generate the five spoken blocks separately, omitting the standalone pause tags. Place them near 0.00, 2.26, 4.75, 8.55 and 10.93 seconds. Keep the bite at 8.33 seconds exposed. No speech track is included.

The second motion pass staggers Nico's arms and legs, strengthens the bend before his leap and the rebound on landing, and gives Luz a faster entrance, head recoil and speaking beats. Retiming to the actual voice take is still pending.

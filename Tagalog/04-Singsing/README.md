# Ang ₱150 na Singsing • Episode 1

[Full HD episode](Singsing-Full.mp4) • [720p episode](Singsing.mp4) • [Caption track](Singsing.srt) • [Audio mix](Singsing-Mix.mp3)

This first full cut is a 24 fps vertical 2.5D production. Blender 5.3.1 Cycles supplied nine still environments and inserts. The animated V2 cast, costumes, poses, effects and camera framing are composited in Node Canvas. Camera moves are pans, pushes and reframing over plates. The dialogue poses follow narration amplitude. Timing and facial cues are approximate.

## Rebuild

From this folder in a full repository checkout with Git LFS, use Node 24, FFmpeg with libass, Open Sans ExtraBold and DejaVu Sans.

```sh
git lfs pull
npm ci
bash build.sh
```

- Edit shots.txt to change camera cuts, reactions and scene assignments. Times are seconds. The last entry is an end marker.
- film.cjs reads CastV2/source and plates. Actor names in the code use G for Gabriel, S for Sofia and A for Adrian.
- Edit scenes/*.blend to change one location. Render it to the matching plates/*.jpg. To regenerate all sets from the procedural source, use Python with bpy 5.3.1 and run python sets.py. The source saves the editable builds in /tmp and plates in this directory.
- captions.py converts cues.txt to Singsing.srt. The SRT is based on the script and approximate speech boundaries.
- The episode uses the complete Pochology voice and the Panaginip music mix. build.sh copies the AAC stream from Singsing-Preview.mp4. That file and Animatic.mp4 contain the previous storyboard visuals.
- To recreate the audio from the three original stems, run bash panaginip.sh /path/to/extracted/stems. Check music usage rights before public posting. The older score.py, mix.sh and separate.py refer to the superseded 1219 track.

[Reels cover • 10 TAON, SINAYANG?! 💔](Thumbnail.png)

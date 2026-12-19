# Ang ₱150 na Singsing • Episode 1

Timing animatic only. The source is the full supplied Pochology recording (309.89 s). Draft captions use script text and approximate speech boundaries. Jun, Bea and Rafi stand in for Gabriel, Sofia and Adrian. Sets and props are simplified boards. Full action, custom wardrobes, lighting and final render remain pending.

Singsing-Preview.mp4 adds the 1219.MP3 instrumental to the timing animatic. Singsing-BGM.mp3 is the episode bed and Singsing-Mix.mp3 includes Pochology. The source and full 12-minute stem stay outside Git. Automated transcription found no intelligible reference speech. Review separation artifacts and music rights before publishing.

Decode 1219.MP3 to stereo 44100 Hz f32le. Run python separate.py UVR-MDX-NET-Inst_HQ_3.onnx input.raw output.raw with NumPy, SciPy and ONNX Runtime. Then bash mix.sh output.raw. Run one job at a time because temporary names overlap.

Rebuild in this directory with python captions.py then python render.py using Playwright, Chromium, FFmpeg with libass and the repo CastV2 library. The HTML preview alone has no burned captions.

## Score cues
- 00:00 Start with the sacrifice. Keep the hook intelligible.
- 01:35 Build hope when the savings are complete.
- 01:54 Break the rising phrase when Sofia says Baby.
- 02:41 Leave room for Mahal na mahal kita and the collapse.
- 03:49 Expose the initials in a quiet gap.
- 04:26 Young Master Gabriel begins the reversal. Hold the musical peak for the corporate reveal at 04:41.
- 05:09.89 End on the seven-day promise.

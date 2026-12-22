# Palayan • Mang Daks at Mang Jose

Use the December 22 Pochology take ending with Jose calling for help. No extra voice, CTA or end card. One 32 mm moving camera. Retain the illustrated Pinya faces, stepped facial poses, glossy edges and fast approaches that settle softly. Two rice fields, a lift gate, and moving tracked harvesters illustrate the comparison. The timing of preharvest drainage depends on the soil and weather. The diagrams are illustrative. The water surface, machinery and mud are animated with keyed motion, not physically simulated.

Run in this folder with the Pinya environment (bpy 5.3, numpy, PIL, ModernGL) and the original ../11-Pinya assets present. Use W=864 python main.py to render the full 4932-frame updated take at 60 fps. python graph.py builds the educational overlays. bash final.sh upscales to 1080x1920, composites the white subtitles and labels, and adds the uncut MP3. python verify.py checks /dev/shm/Palay.mp4. Copy to ../Masters/Palay.mp4. patch.sh and join.sh were used to update just the track closeup in the initial render. The current main.py already includes this path.

python bake.py regenerates /dev/shm/Palay.blend with the camera, reduced transform key sampling and embedded face atlases. Native lighting and procedural water differ from the final GL look. Audio, captions and explanatory graphics are added in post. Dialogue mouth changes estimate speech from cue text and amplitude.

## Action revision V2

Use ../Masters/Palay-V2.mp4 for review. Start in the stuck harvester, return to the gate through a mud splash and keep the December 22 audio and Palay.srt. Jose splashes the water and loses his footing. Daks examines the grain and shows the drainage gate. The diagram timing stays tied to the voice.

W=864 python action_render.py renders to /dev/shm/action.mp4. Then run python action_graph.py, bash finish_action.sh and python verify_action.py. python bake_action.py builds the editable /dev/shm/Palay-V2.blend with the same native preview limitations above. The first splash transition is composited in demo.ass.

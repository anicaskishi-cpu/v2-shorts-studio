# Lubang Island • 45-second V2 edit

[Watch](Island.mp4) · [Small preview](Preview.mp4) · [Clean master](Island-Clean.mp4) · [English subtitles](Island.srt)

The captioned and clean masters share a 1080 × 1920, 30 fps timeline with 1,350 rendered frames. The preview is 540 × 960. The clean master keeps all sound and removes overlay text, including dates. Writing physically on the map, radio and props remains.

The original English Adam voice edit is retained. Its 53.19-second source was condensed to 45 seconds in the parent episode. The new soundtrack brings in footfalls, surf, paper, radio noise and the aircraft. The camera moves through the 3D sets on eased paths, with no transition blur. Depth of field remains on distant objects.

## Story and visual treatment

Lina and Tomas are fictional island residents, portrayed through the V2 cast. Their changes in age mark the passage of time. The historical subject is represented through the voice-over, orders, field equipment and timeline. The file, English documents, simplified map, boat and staging are illustrations. The distant shoreline and forest use environment panoramas and do not show the actual island. The spoken 29 years is rounded. The short omits the violence against residents during the holdout.

| Seconds | Sequence |
| --- | --- |
| 0–5.46 | Drop toward the helmet and pull back to reveal the residents. Cut overhead to the watch. |
| 5.46–9.8 | Approach the assignment folder and slide from the map pin to the name. |
| 9.8–12.57 | Descend in an arc toward the wooden outrigger. |
| 12.57–16.73 | Move over the orders and return to eye level at the desk. |
| 16.73–20.57 | Push toward the radio and pull back to both listeners. |
| 20.57–26.17 | Tilt from the pier to the plane. Follow the leaflet down to the catch. |
| 26.17–30.23 | Rise above the trail as the rain passes and years advance. |
| 30.23–36.33 | Return to the older residents and track the delivery of a letter. |
| 36.33–39.87 | Read the stand-down order from above. |
| 39.87–45 | Pull away from the two residents and reveal the harbour. |

## Editing and rebuilding

Island.blend contains the main scenes on their final frame numbers. The harbour inserts are in Harbour.blend, with local frames 169–251 used at timeline frames 295–377 and local frames 1–168 at 618–785, counting from one. Render with draw.py for the final material, shadow, reflection, and grading passes. F12 in Blender will look different. The project depends on the shared files in Wharf, the parent episode, CastV2, Locations, Cutout and Episode 02. Keep the checkout hierarchy intact.

Use Bash, Python 3.13 with bpy 5.3.1, NumPy, SciPy, Pillow and ModernGL with EGL. Encoding needs FFmpeg with libass and libx264, ffprobe, and Open Sans Extrabold. Run `bash rebuild.sh` from this folder. Set OUT to a temporary frame directory outside Git if desired. The raw voice upload is unnecessary.

[Rainforest Trail](https://polyhaven.com/a/rainforest_trail) is a 4K derivative of the Poly Haven panorama. [Secluded Beach](https://polyhaven.com/a/secluded_beach), [Weathered Brown Planks](https://polyhaven.com/a/weathered_brown_planks), [Forest Ground 04](https://polyhaven.com/a/forest_ground_04) and [Planks Brown 10](https://polyhaven.com/a/planks_brown_10) are used from the existing studio checkout. [CC0](https://polyhaven.com/license).

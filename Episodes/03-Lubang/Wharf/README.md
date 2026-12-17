# Wharf • 8-second look and motion study

[Native 1080 × 1920 film](Wharf.mp4) · [Smaller review copy](Review.mp4) · [Boat asset](Banca.blend) · [Full staging](Wharf.blend)

Two separate beats from the episode are staged together for review. The boat is a wooden double-outrigger fishing craft, shown at anchor. The camera arcs around it. Lina and Tomas are fictional island residents reading a leaflet. The sequence illustrates an excerpt of the existing narration and does not depict Onoda. The craft, printed leaflet and residents are artistic interpretations.

Lina and Tomas now use the original CastV2 Maya and Nico head, hair and expression artwork, with the thin ink limbs, drawn hands and feet. The coastal wardrobes are specific to this shot. Keep those changes local to the outfit function.

In Blender, frames 1–168 are the character action and frames 169–240 the boat. The edit puts the boat first. Sound.wav includes a cut from Adam's narration and synthesized effects. The SRT contains only that excerpt. The episode master in the parent folder is untouched.

For an isolated boat in native Cycles, open Banca.blend. The film uses the custom OpenGL renderer on geometry exported in memory from the Blender scene. The full shot uses a CC0 environment panorama for the distant shore and sky. Foreground water, reflection pass, wharf, hull, rigging and props are rendered from the scene. The panorama is a visual stand-in for the island, not a geographic match. Native F12 output differs from the edited film.

## Regeneration

Use Python 3.13 with bpy 5.3.1, Pillow, NumPy, SciPy, ModernGL with EGL, the parent episode, CastV2 and Locations sources. FFmpeg needs libass and Open Sans Extrabold. Run from this folder.

~~~sh
python layout.py
python boat_asset.py
python cut.py
W=1080 OUT=frames python render.py
OUT=frames bash encode.sh
~~~

Poly Haven [Secluded Beach](https://polyhaven.com/a/secluded_beach) and [Weathered Brown Planks](https://polyhaven.com/a/weathered_brown_planks) are [CC0](https://polyhaven.com/license). The episode's original wood texture and source libraries are also used.

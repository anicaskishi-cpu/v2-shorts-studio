# Niyog V3 • Ben wardrobe integration

Full video paused by creator. This milestone covers wardrobe only. Start with Niyog-Ben-v07.blend and review/Ben-Fit.mp4. The 229-frame sample joins portions of the existing recording for checks, not a single uninterrupted take. The face, lip timing, camera curves and original voice are retained. Use the same Saging colors. Camera source and directions are in reference/. The native camera has fixed per-shot parent alignments for this set.

## Rig

In Blender 5.3.1 the original 112 clothing meshes are appended from wardrobe/ as one collection. Only the common fit control is scaled. Follow CAST → Mang Tino | Torso → Ben | Wardrobe fit → Wardrobe.002. The original material nodes and modifiers are live. Garment includes its own relief. Never add another. The old SVG clothing was removed from the separate Tino card source and the legs are drawn behind the hem. Body/arm motion is baked per frame with separately keyed expression cards.

## Rebuild in a new copy only

Use the libraries and face generation steps in ../07-Niyog and ../08-Niyog. From here use Python with bpy 5.3.1, Pillow, NumPy, ModernGL and EGL as PY. Have Node with @resvg/resvg-js, and FFmpeg installed.

    mkdir -p stripped tests segments review
    node strip.cjs
    BUILD=1 W=270 "$PY" run.py
    "$PY" light.py
    STILL=1 "$PY" qa_blend.py
    sh test_fit.sh "$PY"

The video test uses the evaluated mesh and ModernGL studio lighting. Blender Cycles checks use the supplied materials and a separate daylight setup. Results differ in highlights, sky, soil and particles. No full render at this checkpoint. Original source and attribution in wardrobe/READ-ME.md. Confirm licence version before distribution. Modeling reference credit per supplied notes: pantaz, Thingiverse 2947647, https://www.thingiverse.com/thing:2947647, CC BY, adaptation with garment weights and smoothing.

# Bakit Nilalagyan ng Asin ang Puno ng Niyog?

[Full HD](../Masters/Niyog-V3.mp4) and [mobile](Preview.mp4) verified with fit 3. 2711 frames at 30 fps, zero duplicate frames, full VO and 181 caption samples checked. Use Niyog-Tailored.blend. The Blender camera action is checked against v07 keys and retargeted with a fixed parent transform per shot. final_scene.py uses the evaluated wardrobe and Nature meshes. ModernGL lighting approximates the warm Saging palette and differs from the Cycles stills.

Run from this folder with Blender Python 5.3.1 in PY and FFmpeg with libass. Move old segments aside when changing inputs. The renderer resumes by frame count.

    mkdir -p segments tests
    python mix.py
    "$PY" run.py
    sh export.sh
    python check_captions.py ../Masters/Niyog-V3.mp4
    python cuts_check.py

## Latest garment revision

Open Niyog-Tailored.blend. Original clothing remains in Basis. Smooth left fold and Subtle fullness are independent, reversible shape keys, both set to 1. Set the second to 0 for original size. Rebuild with tailor.py after nature_fit.py. Review Tailored-0365 and Tailored-1608.

## Latest • Nature v07

Open Niyog-Ben-Nature.blend for the earlier Nature fit. It is a separate Cycles scene with the original 11 nature assets, a linked palm instance for the comparison, the previous fruit clusters and the original Ben wardrobe. Reference images in review/Nature-*.png were rendered from that file. Ben-Fit.mp4 predates the environment change. The production renderer now includes these assets and hand offsets.

From this folder with Blender Python 5.3.1, rebuild and verify using

    "$PY" nature_fit.py
    CHECK_FILE=Niyog-Ben-Nature.blend "$PY" qa_blend.py
    SAMPLES=7 "$PY" nature_preview.py 1608 365 1 758 171 1609 1610

Sunlit clearing, foliage and mountain node trees are supplied in nature/. Background grove and front ridge were shifted for camera clearance. Preserve the fixed sky and cloth side lights, original covered garment, face animation, voice and camera. Preview salt is supplemental geometry. Motion review and a full export remain pending.

# Niyog V3 • Ben wardrobe integration

Earlier wardrobe milestone. This milestone covers wardrobe only. Start with Niyog-Ben-v07.blend and review/Ben-Fit.mp4. The 229-frame sample joins portions of the existing recording for checks, not a single uninterrupted take. The face, lip timing, camera curves and original voice are retained. Use the same Saging colors. Camera source and directions are in reference/. The native camera has fixed per-shot parent alignments for this set.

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

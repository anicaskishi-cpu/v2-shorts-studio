# Bakit Nilalagyan ng Asin ang Puno ng Niyog?

Episode 07 • Taizn Clips • 92 seconds, 30 fps vertical

The supplied Pochology VO runs intact for 90.36 seconds. The sawsawan punchline is the final spoken line. Follow and farewell are on screen only. Mang Tino wears the barong. Mang Kanor uses V2 slot 3 in orange and overalls. Speech energy and vowel estimates drive the mouth poses, with manual speaker windows.

The packet rip, salt fall, plantation, simplified salt ions, roots, wilt and split coconut are illustrations. The pictured amount is not a fertilizer dose. For real use consult a local agricultural adviser about soil conditions and chloride needs. The music bed comes from episode 01 with new synthesized effects. Confirm music rights before publishing.

## Rebuild

Use this directory with the full repo including CastV2, 01-Saging and 03-Kuwago. Requires FFmpeg with libass, Open Sans ExtraBold, Node with @resvg/resvg-js 2.6.2, Python with NumPy and SciPy, and a render Python with bpy 5.3, ModernGL, EGL, NumPy and Pillow.

    mkdir -p faces tests ../Masters
    python track.py
    python prepare.py
    node faces.cjs
    W=360 "$RENDER_PY" movie.py 0 14 46 211 510 1242 1956 2732
    "$RENDER_PY" movie.py
    sh export.sh

Set RENDER_PY to the render interpreter path. Set NODE_PATH if the Node module is installed outside this tree. movie.py writes the clean intermediate to /tmp/ni-clean.mp4. export.sh regenerates captions, mixes the soundtrack, exports both sizes and verifies decoded frames and VO correlation. Asin.png is the render texture from label.svg.

Niyog.blend is a geometry study of the orchard, palm and pouch, not a standalone movie timeline. SAVE=1 with movie.py rebuilds that study. The production source is movie.py and the scripts it loads. Blender provides camera and scene data. ModernGL renders the motion, materials and V2 character planes. Adjust the opening in story.py and subsequent shots in science.py.

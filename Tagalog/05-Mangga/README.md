# Bakit binabalutan ng dyaryo ang mangga?

Mang Tino (barong) and Mang Kanor (overalls) return in the orchard. Start directly on the paper moving around the fruit. The creator removed the spoken introduction. Keep the complete Pochology recording with the comment prompt and farewell. Follow Taizn Clips appears visually.

## Rebuild
Use Python 3.13 with bpy 5.3.1, ModernGL EGL, SciPy, Pillow and NumPy, plus FFmpeg with libass and Open Sans Extrabold. Run from this folder with the older episode directories present.

1. Run `bash draw.sh` to create 3000 1080×1920 JPEGs at 30 fps.
2. Run `bash export.sh` to create the master in ../Masters and 540p Preview.mp4. Run `python verify.py` to check both.
3. To regenerate the editable orchard mesh with vertex colors run `SAVE=1 python main.py`. The animation uses the same procedural geometry, the Blender camera and meshes from 03-Kuwago/Bolo.blend, directional V2 faces, and ModernGL shaders. Mangga.blend is an orchard geometry asset. Rendering the movie requires the scripts.

The supporting track comes from 01-Saging/Farm.wav with extra paper, fly and cue sounds. 03-Kuwago/forest_ground_04.jpg is the Poly Haven CC0 soil texture. lines.txt and captions.py generate Mangga.srt and the styled ASS including the follow overlay. Caption and mouth timing are approximate. Insect anatomy, eggs, fruit interior and development time are stylized and magnified.

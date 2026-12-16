# Cutout Studio V2 • Cast 01

12 new characters plus Kit and Pip. Front-facing 2.5D paper cutouts for vertical comedy. The off-center white contours, ink limbs and outfit proportions follow the V2 cast. Each head has small contour variations. Large turns will reveal the thin layers, so keep the camera near the front.

## Quick start

1. Extract the ZIP. Open **CastStudio.html** in Chrome. It works offline.
2. Pick a character and change **Hair & accessories** or **Outfit**. Glasses, jewelry, the moustache, hats and headphones travel with their matching hairstyle.
3. Choose a reaction first. It suggests a gesture and head tilt. Select a different pose or adjust the tilt afterward. **Head only** toggles a square close-up. **Reset character** restores that character's original styling.
4. **Save PNG** exports transparent artwork at 1080 × 1920 full body or 1280 × 1280 head only. **Save SVG** keeps editable groups for the contours, hair, reaction, clothes and limbs. The colored preview card stays in the browser.

For quick edits, drop a file from **PNG/Name** onto a 9:16 timeline. The 336 prebuilt images pair each of 14 characters with all 24 reactions in their original outfits. The ten gestures are available in Cast Studio. Choose one shared pose and tilt for consecutive reaction exports if you want only the face to change.

## The last snack

Try Nico as the customer, Maya as the next person in line and Rafi as the silent witness. Cut from Nico's Smug to Blink to Panic as the bag hangs from the coil. Let Rafi hold SideEye while Maya points at the pickup flap. Switch to Nico's head-only Deadpan for the reveal.

## Blender 5.3.1

- For a single character, open **Blender/Name.blend**. Scrub the markers on frames 1–288 at 24 fps. Each reaction lasts 12 frames. See **Reactions.png** or **Index.csv** for the exact cues. F12 renders with transparent film and flat Workbench material colors.
- To use the whole cast, add the extracted **Blender** folder in Preferences → File Paths → Asset Libraries. Choose **V2 Cast** in the Asset Browser. Each named collection has a preview and tags. Previews illustrate the character in a pose.
- For directly editable objects in your own scene, use File → Append → Name.blend → Collection → Name. Scene markers and the portrait camera belong to the standalone file. Move the named root, rotate the head around its local Y axis and edit the Wardrobe group for clothing. The stick limbs are baked strips, with no IK controls.
- Blender and GLB ship in a neutral body pose with a stepped **face** sequence. The gesture variations in Cast Studio and PNG are drawn separately. Blender uses flat color, while the web and PNG versions add a slight edge gradient. The reaction sequence is a selection reel. Pick your cues before using a character in a scene.

## Three.js

Load a GLB with GLTFLoader and place a camera on the positive Z side facing toward the origin at about y = 1.5. Use ambient lighting or unlit materials. Call the following after loading, with THREE imported.

```js
const mixer = new THREE.AnimationMixer(gltf.scene)
const faces = THREE.AnimationClip.findByName(gltf.animations, 'Faces')
mixer.clipAction(faces).play()
function showFace(index) {
  mixer.setTime(index * 0.5)
}
showFace(6) // Panic
```

Keep this mixer at the selected time until the next cue. The Faces clip loops after 12 seconds. Index.csv uses zero-based indices.

## Source files

The finished files work without rebuilding. To regenerate in a copy of the folder, use Python 3.13 with bpy 5.3.1 and numpy, Node.js 24 and @resvg/resvg-js 2.6.2. The contact sheets use Open Sans. From this directory in a Bash shell with the Python environment activated, run the commands below. This overwrites the generated files.

```sh
npm install --prefix source @resvg/resvg-js@2.6.2
bash source/make.sh
```

Edit source/styles.py for the roster and new looks, paper.py for facial drawings and art.js for gestures. The HTML template is source/library.html. Run node source/pack.cjs preview to update CastStudio.html and the sheets from the baked JSON drawings.

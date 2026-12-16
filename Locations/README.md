# Location Studio V2

Dalawang 3D set ang laman ng pack. May hiwalay na evening lighting ang panaderya. Ginamit ang sariling V2 cast at original na geometry. Yung crop sa Reference-study.png ay mula sa kanang panel ng in-upload na video para sa paghahambing lang. Hindi natin alam ang eksaktong software, lens at lighting ng reference.

## Kung still image ang kailangan

1. Buksan ang LocationStudio.html sa browser. Puwede kang magpalit ng lugar habang pareho ang character, damit at reaction.
2. I-drag ang character sa daan. Ang Size ang pang-adjust sa laki. Kapag inilayo ang character, itaas nang kaunti ang paa sa frame at paliitin ang figure.
3. Pumili ng reaction, saka baguhin ang pose at head tilt. Pindutin ang Reset shot para ibalik ang default ng lugar.
4. Save PNG exports 1080 × 1920. Background only removes the actor. The offline tool layers one cutout over a still image with a simulated shadow. Foreground plants will not cover the actor in the tool. Use Blender for real depth, shadows and camera moves.

Sa Shots folder, may Cast at Empty PNG bawat look. Cycles render ang mga ito, kaya kasama ang tunay na anino at depth ng set sa Cast version. Parehong frame 1 ang magkaparehong pares.

## Kung camera movement ang kailangan

Open Blender/Gate.blend, Bakery.blend or Evening.blend in Blender 5.3.1. Press Numpad 0 for the camera if necessary. Use Rendered shading or F12 to see the final lighting. The simpler Solid viewport cannot show the packed character texture and transparency correctly.

- 24 fps, frames 1–96. The camera moves forward and sideways, with keyed focus distance. The character holds a pose. Render Animation generates a PNG sequence in the frames folder next to the blend file. Choose a new output directory before rendering another take.
- Toggle the camera icon of collection 90 in the Outliner for a clean background. All cast images are packed.
- To swap a character, select the actor in collection 90. In Shader Editor, open another transparent, full-body 1080 × 1920 Cast V2 PNG in the Image Texture node. Pack Resources again if you plan to share the file. Poses with a different ground line may need a small Z adjustment.
- To animate a performance, hide the sample image plane and append an editable actor collection from Cast V2. Face it toward the camera. The 3D scenery can move independently from the planar character.
- The other collections separate the masonry, vegetation, facade, lamps, etc. Similar shapes share a mesh. In Edit Mode hover over a connected piece and press L to select it. P → Selection makes it a separate object. Sign lettering is converted to meshes.
- The Blender files are tuned for previews. Increase Cycles samples for smoother final animation, especially in the warm shelf lighting.

## Paano panatilihin ang itsura

**Silhouette.** Put the face against a quiet area. When a lamp pole, tree or sign runs through the face, move it sideways or shift the camera.

**Depth.** Start with something close to camera, put the action on an open patch of ground, then show a distant feature through an opening. In Sun Gate, follow the flowers, Kit, the arch, then the hills. In the bakery, follow the pots, Maya, bread shelves and upper windows.

**Materials.** Break up large surfaces at three sizes. On the gate, use the arch and towers, separate stone courses and small marks in the stone. The shop uses the same principle with window bays, individual shutters and visible wood grain. Reserve high contrast for the character and the prop needed for the joke.

**Light.** Use the same sun and sky for scenery and cast shadows. The paper figure has a small emission component to protect ink lines and facial readability. In Evening, cooler sky fill and warm practical lights replace afternoon sun without moving the storefront.

## Optional rebuild

The finished blend files and offline tool are self-contained. For a rebuild in a copy, use Python 3.13, bpy 5.3.1 and Node.js. Bakery construction uses the locally installed URW Bookman Demi font. Set the path in source/bakery.py if necessary. Scripts replace matching outputs.

```sh
python source/build.py Gate
python source/build.py Bakery
python source/evening.py
NS=8 python source/render.py Gate Cast Empty
NS=8 python source/render.py Bakery Cast Empty
NS=7 python source/render.py Evening Cast Empty
node source/pack.cjs
```

Use PCT=34 NS=3 FRAME=96 with the render script and the output name Test for a quick framing check. The HTML generator embeds the three Empty PNGs and the local SVG drawings in source/art.

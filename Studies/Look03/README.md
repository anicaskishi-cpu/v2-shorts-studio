# Royal Salo • Courtyard lighting and motion study

[Watch the 13-second cut](Royal-Salo.mp4) · [Camera still](Gate.png) · [Editable Blender scene](Courtyard.blend)

Ginamit ulit ang acting, Tagalog mix at punchline ng Episode 02. Pareho ang audio para mas madaling ikumpara ang visual changes. Ang bagong set ay variation ng Sun Gate. Si Nico ang naka-royal blue, si Maya ang may warm red apron, at si Lola ang naka-plum.

## Pagbasa sa bagong reference

Ang source ay vertical 720 × 1280, 30 fps, humigit-kumulang 62.3 seconds. Base ito sa mga nakikitang frame. Hindi matutukoy sa exported video ang engine, focal length, eksaktong mesh, o kung baked ang lighting. Ang “2.5D” dito ay paraan para makuha ang itsura. Puwedeng gumamit ang source ng ibang rig.

| Approx. time | Makikita at dahilan kung bakit gumagana |
|---|---|
| 0–3 s | Establishing mula sa itaas, papalapit sa daan at gate. Lumiit ang nakikitang bahagi ng paligid habang lumalaki ang subject. Nagsisilbing leading lines ang dalawang gilid ng daan. |
| 3–5 s | Dumadaan sa blurred grass bago makita ang crowd. Tinutuloy ng motion direction ang naunang tingin. |
| 5–8 s | Warm interior framed by a dark doorway. Malakas ang value change sa labas. Kita ang pagbagsak dahil kita ang contact sa pavement. |
| 7.8–8.8 s | Sa samples bawat dalawang frames, lumalaki ang pulang detalye at puting damit. Mga 8.2 s, puti at asul na emblem ang pumupuno sa screen. Saka bumubukas sa buong character. Ipinapakita pa rin ang caption sa ibabaw ng blur. |
| 9–14 s | Ang parapet ang foreground frame. Sa two-shot, mas maliit at mas mataas sa ground plane ang kusinero. Paghiwalay ng actors sa lalim ang nagbibigay ng scale kahit parehong flat ang mukha. |
| 15–18 s | Iba-ibang laki ng barrel, may patong, may nasa platform. Sa 16.9–17.35 s halos nakapirmi ang composition. Mga 17.43 s papasok ang blur, 17.6–17.8 s napupuno ng orange ang frame, saka apoy ang lumilitaw. |
| 18–24 s | Amber sky, sunlit haze sa malayo. Ang hourglass sa harap ang nagtatakda ng scale, may action pa sa likod. |
| 24–35 s | Bumabalik ang blue sky at limestone bilang location cue. Paulit-ulit ang barrel at parapet sa ibang framing para madaling matandaan ang layout. Biglang overhead para ipakita ang distansiya. |
| 35–41 s | Reaction close-ups na may tilt, saka malawak na view ng kurbadong daan. Mabilis ang travel at mas kalmado ang mukha kapag may kailangang basahin. |
| 41–49 s | Cutaway sa dilaw na slide para ipakita ang pagdulas. Ang macro ng sapatos ang nagpapaliwanag ng contact sa surface. |
| 49–56 s | Nasa foreground ulit ang hourglass. Long road, arch, at mababang moving camera ang nagbabalik ng direksiyon ng action. |
| 57–62.3 s | Maliit na silhouette laban sa malawak na langit. Sinusundan ng camera ang trajectory hanggang halos kulay na lang ang frame. |

## Kulay at proportions

Approximate screen samples sa 12.8 s, median ng 9 × 9 patches sa pinalaking crop ng 396 × 704 review frame. Apektado ng ilaw, compression at resizing. Huwag ilagay nang diretso bilang linear shader values.

| Bahagi | Screen RGB |
|---|---|
| Bato sa pader | `#987C64` |
| Buhangin sa harap | `#CDBEA7` |
| Pisngi sa shade | `#A8866D` |
| Balikat na metal | `#A49C95` |
| Asul sa magkabilang side ng tunic | `#708AD7`, `#6D8AD6` |
| Banayad na puti ng emblem | `#D0D0D6` |
| Manggas ng kusinero | `#E3B763` |

Sa parehong crop, ang mukha ng commander mula brim hanggang baba ay humigit-kumulang 90 × 75 pixels. Ang helmet kasama ang plume hanggang baba ay mga 155 pixels sa ~390 pixels na visible height. Ang kusinero kasama ang sumbrero ay nasa ~100 sa ~295. Ihiwalay ang sukat ng mukha sa buong head silhouette. Patag ang upper face sa ilalim ng helmet, halos tuwid ang sides at lumiliit ang panga. May black contour, maliliit na kilay at talukap. Kita pa rin ang highlight sa curved metal kahit simple lang ang mukha.

Sa version natin, mas malapad at bilugan pa ang pisngi, mas mahaba at manipis ang mga binti at mas malinis ang guhit. May art direction ng V2 sa mata at bibig. Sa susunod na rig pass, unahin ang flatter jaw at segmented sleeves, saka dagdagan ng asymmetry ang brows. Mas kapansin-pansin ito sa close-up kaysa dagdag na polygons sa background.

## Paano binuo ang test

- Ang layo ng bariles sa camera ay iba sa pinto at towers. Pag umikot ang camera, dumadaan ang gilid ng bariles sa harap ng pader. Ang bawat stave, hoop, arch segment at crenellation ay geometry.
- Normal maps ang nagbibigay ng fine relief sa sahig at pader sa custom render. Isang plane ang paving kaya walang tunay na silhouette bawat bato. May directional shadow map, dagdag na contact shading sa starting marks, warm light sa gate at distance blur. Mas regular ang masonry at mas malinis ang floor natin. Kulang pa sa worn corners, accumulated dirt at malayong landscape.
- Ang V2 face, hair, tunic, eyes at mouth ay layered drawings. May volume ang bread, shoulders, kamay at shoes. Nakaharap sa camera ang rig habang gumagalaw ito. Sa mabilis na action, inuuna ang pagbabago ng pose bago ang hold.
- 0–1.5 s crane dive. 2.04–2.38 s horizontal whip. 2.8–4 s low orbit. 4–4.5 s facial punch-in. 5.04–5.50 s zoom papasok sa golden crust at palabas sa tracking shot. 6.5–8.5 s jump, interception at bite. 9.5 s pan kay Lola. 10.8–12 s slow push, tapos reaction. White at coral captions ay idinagdag pagkatapos ng blur.
- 24 fps ang edit para panatilihin ang 312-frame performance at Grandma-only ending ng existing mix. Ang 30 fps ng reference ay mas maraming motion samples bawat segundo.

## Rebuild from this directory

Python 3.13, bpy 5.3.1, NumPy, Pillow, ModernGL with a headless EGL context, FFmpeg with libass. Keep the CastV2, Locations, Cutout and Episodes folders in place. The scripts reuse their rig, camera keys, set builder, shaders and final mix.

~~~sh
python build.py
W=720 python render.py
python render.py poster
bash finish.sh
~~~

Blender contains the camera, animated meshes and packed diffuse textures. The video uses the custom OpenGL pass in render.py for normal maps, color, light falloff and zoom blur. The viewport and Blender F12 will differ. Gate.png uses a separate wider camera for inspection.

Textures from Poly Haven under [CC0](https://polyhaven.com/license) — [Rustic Stone Wall](https://polyhaven.com/a/rustic_stone_wall) and [Cobblestone Floor 03](https://polyhaven.com/a/cobblestone_floor_03), 1K diffuse and OpenGL normal JPGs. The uploaded reference footage is excluded.

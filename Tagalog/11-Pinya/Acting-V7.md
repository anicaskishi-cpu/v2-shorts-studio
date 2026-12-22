# Pinya V7 • Pag-arte sa glossy 2.5D

12 segundo lang ang test. Pinya-V7-Preview.mp4 ang visual reference. Blender 5.3.1 Python ang scene at baked transforms sa Pinya-V7-Acting.blend. Custom GL ang final highlights at facial deformation, FFmpeg ang captions. Kaya may pagkakaiba sa Blender viewport.

## Mula sa Claude + Three.js tutorial

Mga piniling frame at audio segment ang sinuri. Walang source code ng tutorial na nasuri.

- 1:46–1:51 • 48 shots sa 65 segundo, average 1.35 s. Sa continuous camera natin, palitan ang sentro ng atensyon sa pamamagitan ng kilos, tingin o paglapit. Puwedeng humaba ang hold kapag mahalaga ang reaksyon.
- 1:52–2:20 • Magkakahiwalay ang pagpili ng build, buhok, accessories at kulay. Panatilihin ang pagkakaiba ng maputing barong at bigote ni Daks at madilim na spiky hair, orange at denim ni Jose.
- 2:05–2:09 • Sa slider, nauuna ang gilid ng buhok sa pagtakip sa malayong mata. Sa likod, buhok na lang ang ulo. Ang posisyon ng mga kamay ay halos pareho. Flat drawing ang tawag niya rito. Hindi matitiyak kung sprite swap, UV scroll o procedural drawing ang mismong code.
- 2:28–2:58 • Buuin ang lupa at daan bago ulitin ang halaman. Mainit na araw sa gilid, malamig na kulay sa dilim. I-test ang ilaw sa parehong frame bago magdagdag ng dekorasyon. Pinanatili ang Pinya lighting sa V7 para kilos ang maikumpara.
- 3:10–3:34 • Gumagana ang pingga at nakakapit ang kamay. Sa Pinya, iisang world target ang sinusundan ng crown at grip point sa pagsalo. Gumagalaw ang siko ayon sa distansiya mula sa balikat. Stylized bend ito, walang rigid-body simulation.
- 3:40–4:02 • Isabay ang pandiwa sa katawan. Bahagyang yuko, mabilis na tulak, maikling panginginig habang may puwersa. Bigyan ng kilos ang nakikinig. Sa demo, slow push lang habang nagtutulakan. Nanatili ang dating continuous aerial path sa test.
- 4:04–4:30 • I-preview ang unang sampung segundo na may tunog. Hanapin ang pinakamalaking problema sa contact bago mag-full render. Sa reference, nakatali sa nakikitang kilos ang tunog. Walang camera whoosh. Ginamit ang existing Take.wav sa test, walang bagong sound design.

## I-review sa V7

1. 0–1.63 s • Sundan ang itak at korona. Pagkasalo, bahagyang lumulubog at bumabalik si Daks.
2. 1.63–4.03 s • Nagkakaiba nang mga pitong frame ang pagtaas ng mga kamay ni Jose. Nakapirmi ang mga paa habang gumagalaw ang katawan.
3. 4.03–6.65 s • Buwelo sa sagot ni Daks. Tingnan ang pagitan ng barong at mesa.
4. 6.65–8.57 s • Bahagyang impis bago magulat, mabilis na unat, sandaling panginginig, dulas at rebound.
5. 8.57–12 s • Bumababa ang kamay ni Jose habang bumabalik ang pansin kay Daks. Ang bibig ay nakabatay sa lakas ng boses at tinatayang timing ng mga letra sa bawat salita.

Susunod na hiwalay na test para sa pagtalikod. Gumuhit ng tatlong-kapat, profile at likod bawat character. Iisang nakikitang drawing bawat actor. I-offset ang ilong, pisngi at bigote ayon sa tingin, itago ang malayong mata sa profile. Iwasan ang crossfade ng dalawang ulo. Sukatin ang angle mula sa camera at direksiyong gustong harapin ng actor para hindi palaging nakatitig sa lens.

## Rebuild sa kasalukuyang workspace

Gamit ang Python environment na may bpy at ModernGL, patakbuhin sa folder na ito ang check7.py, bake7.py, acting.py at bash preview7.sh sa pagkakasunod. Kailangan ang mga lokal na Pinya assets at Take.wav.

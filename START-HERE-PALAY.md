# V2 Shorts Studio • Kumpletong handoff sa bagong Codex

## I-paste ito sa bagong chat kasama ng MD

> Ikaw ang senior animation engineer, direktor at editor ko. Tagalog o casual Taglish tayo. Basahin ang buong handoff, pagkatapos ay AGENTS.md at HANDOFF.md sa aking private v2-shorts-studio repository. I-check ang actual na checkout, Git LFS, references at pinakabagong request. I-report muna kung aling assets ang tunay na nabuksan mo. Palay V2 ang kasalukuyang baseline. Panatilihin ang original na cast, voice at art direction kung revision. Huwag ulitin ang render kung review lang. Kapag may bagong topic, iangkop ang lokasyon, props, poses at graphics. Huwag kopyahin ang lumang eksena. Gamitin ang workflow sa ibaba mula script hanggang QA at backup. Walang public upload maliban kung hayagan kong sinabi.

## 1. Paglipat ng account

Ang Markdown na ito ay gabay. Walang naka-embed na audio, video, login, Blender mesh o buong chat. Ang bagong account ay kailangang may sariling awtorisadong access sa https://github.com/anicaskishi-cpu/v2-shorts-studio . Kapag walang access, ipaconnect ang tamang GitHub account o hilingin ang project export na kasama ang totoong LFS files. Hindi gumagana bilang access key ang shared chat link. Huwag humingi ng password o token sa chat.

Kung may checkout na, tingnan muna ang status at branch. Huwag i-reset ang trabaho ng iba. Para sa sariwang Linux checkout na may Git LFS at GitHub authentication, puwedeng piliin lang muna ang production dependencies.

```bash
GIT_LFS_SKIP_SMUDGE=1 git clone https://github.com/anicaskishi-cpu/v2-shorts-studio.git
cd v2-shorts-studio
git lfs install --local
git lfs pull --include="Tagalog/11-Pinya/**,Tagalog/13-Palay/**,Tagalog/Masters/Palay*.mp4,Tagalog/Masters/Pinya.mp4,Tagalog/Masters/Saging-Full.mp4,Tagalog/Masters/Sungay-BeanFull.mp4"
git status --short
git log -3 --oneline
git lfs ls-files
cat AGENTS.md HANDOFF.md
```

Kung pointer lang ang media, i-fetch muna. I-verify gamit ang ffprobe, file at aktuwal na preview. Hindi kailangang galawin ang Windows drive E:. Ang /workspace at /dev/shm ay paths sa lumang Linux session at maaaring mawala.

## 2. Saan tayo nagsimula

- Sa Tagalog/01-Saging at Masters/Saging-Full.mp4, ang unang pagkuha at paggamit ng itak ang creative reference. Umabot sa 2.1M views ayon sa creator. Posibleng tumulong ang agarang aksyon. Walang patunay na iyon lang ang dahilan o kailangan munang matapos ang distribution bago mag-post.
- Sumunod ang itlog, kuwago at daga, mangga, suhi at niyog. May ilang bersyon at magkakaparehong numero ng folder. Hanapin ayon sa pangalan. Gamitin ang niyog para sa barong at nature history. Hindi awtomatikong available ang lahat ng dating attachment, camera ZIP o tutorial sa bagong account.
- Hiwalay ang Singsing nina Gabriel at Sofia, mula sa ipong ₱150, pagtataksil, pagbalik sa pamilya hanggang cultivation. Tingnan ang 04-Singsing, Singsing-Ep02 hanggang Ep04 at Ang-Wakas. Panoorin ang totoong ending bago magsulat ng sequel. Yellow captions ang seryeng ito. Lumipat mula Panaginip sa bagong instrumental para sa mga sumunod na bersyon. I-check ang rights at aktuwal na files. Huwag idagdag ang musikang iyon sa Palay.
- Sa Sungay, gamitin ang Masters/Sungay-BeanFull.mp4 para sa acting, comedic impacts at paglipat sa educational diagrams. Sa 11-Pinya at Masters/Pinya.mp4, kunin ang kulay, malinaw na environment, mukha at camera. Inalis na ang whip pans. Sa 12-Baboy, ang mahalagang lesson ay ipakita ang pagkagat bago ilabas ang paliwanag ng infection.
- Sa 13-Palay, masyadong matagal bago may nangyari sa V1. Hiling ng creator ang parehong voice-over, action sa unang segundo at may ginagawa sila habang nagsasalaysay. V2 ang sagot. Itago ang V1 bilang comparison.

## 3. Creative direction

Si Mang Daks ang nakatatandang tahimik at mahusay. Kalbo, uban sa gilid, puting bigote, cream na barong na may burda, butones at orihinal na covered contour. Dating tawag sa ilang assets ay Ben o Mang Tino. Si Mang Jose ang payat, matinik ang itim na buhok, orange shirt, denim overalls at mayabang. Karaniwang sa kanya bumabalik ang biro. Panatilihing expressive ang kilay, mata, ilong at bibig na parang iginuhit. Galing sa kilos at timing ang comedy.

Glossy ivory 2.5D bean. Isang curved surface bawat bahagi, banayad na reflective rim at lilim sa gilid. Iayon ang expression sa camera at direksiyon ng tingin. I-check na iisa ang ulo at katawan sa profile at likod, walang dobleng mukha o lumulutang na bigote. Manipis na ink limbs. Iwasan ang bilog na mascot, blocky na Roblox, at full 3D human replacement. Realistic 3D ang set at props. Malinaw na foreground, gitna, bundok sa malayo, halaman, contact shadows at may kulay na ambient light. Walang haze na parang apoy.

Isang moving camera, 32 mm baseline. Simulan sa aktuwal na pangyayari. Sumunod sa kamay, paa o bagay, lumipad sa kurbadong aerial path, mabilis sa gitna at sabay pabagal ang posisyon, tutok at focus sa landing. May kaunting drift para mabasa ang reaksyon. Walang whip pan, hard cut o transition blur. Ang maikling putik sa V2 ay espesyal na pantakip sa flashback. Hindi kailangan sa bawat video.

## 4. Mula idea hanggang recording

1. Kapag topic lang ang tanong, magbigay ng numbered Filipino trivia ideas na may malinaw na bagay na magagalaw sa unang segundo. I-verify ang kaalaman bago mag-record. Huwag mangako ng views.
2. Sa napiling topic, unahin ang pagmamalaki ni Jose, tahimik na demonstrasyon ni Daks, pisikal na resulta, paliwanag at balik sa biro. Gumamit ng maikling Tagalog na may bracketed ElevenLabs cues sa iisang copyable box. Default 30–45 s para sa bago, pero ang haba ng approved MP3 ang susundin.
3. Kapag may recording na, pakinggan at markahan ang phrases, pauses at speaker. Huwag sapilitang magdagdag ng intro, CTA o recap. Sa Palay, tanggal na ang hanggang-leeg joke, follow at paalam. Tapos sa paghingi ng tulong ni Jose. Walang kailangang bagong script o recording.
4. Ilista bawat phrase at katapat na kilos, sanhi, resulta, reaksyon, camera at graphics. Kahit naka-mute, dapat nababasa ang pangyayari. Ang camera orbit lang ay hindi sapat na action. Huwag igalaw ang bibig ng nakikinig habang offscreen narrator ang nagsasalita.

## 5. Palay V2 timing guide

| Segundo | Kilos at kuha |
|---|---|
| 0–1.6 | Makina sa putik, gulat ni Jose, tilamsik patungo sa lens sa unang sigaw. |
| 1.6–9 | Ilang araw bago anihin. Umaangat ang harang, umaagos ang tubig. Iugnay ang tanong ni Jose sa kanal. |
| 9–19 | Kilos sa tubig, tilamsik kay Daks at reaksyon. |
| 19–28 | Ipakita ang kaibahan ng bukid, pagtapak at pagtilamsik. |
| 28–37 | Yumuko si Daks, magpakita ng uhay, bumalik sa harang. |
| 37–46.6 | Paglipas ng panahon at animated na cross-section ng lupa. Ang 7–10 araw ay depende sa lupa at panahon. |
| 47–55 | Lakad at pagdulas ni Jose, malapitang tingin sa track ng makina. |
| 55–67.5 | Butil at paghahambing ng sapat at kulang na tubig. |
| 67.5–82.2 | Araw ng anihan, dalawang makina, pagbaon at paghingi ng tulong. |

Ang timing sa table ay gabay. Para sa eksaktong mga salita at oras, gamitin ang voice.mp3, cues at Palay.srt. Ang mga susunod na linya ay transcript ng captions ng kasalukuyang take. Hindi ito bagong ElevenLabs script.

```text
00:00,000 Hoy!
00:00,600 Mang Daks!
00:01,600 Bakit mo pinapaagos
00:02,860 lahat ng tubig
00:03,640 sa palayan mo?!
00:04,790 Wala ka na bang
00:05,630 pambayad sa tubig?!
00:07,540 Tingnan mo ’yung
00:08,430 palayan ko!
00:09,360 Hanggang tuhod
00:10,280 ang tubig!
00:11,390 Samantalang ’yang sa ’yo…
00:13,020 konti na lang,
00:14,000 disyerto na!
00:15,870 Sige lang, Mang Jose.
00:17,410 Magkita tayo sa anihan.
00:19,280 Pero bakit nga ba
00:20,490 sinasadyang patuyuin
00:21,700 ng mga magsasaka
00:22,710 ang kanilang palayan
00:23,910 bago anihin?
00:25,200 Hindi ba kailangan
00:26,220 ng palay ang tubig
00:27,480 para mabuhay?
00:28,570 Kapag malapit nang
00:29,610 anihin ang palay,
00:30,820 unti-unti nang nababawasan
00:32,310 ang pangangailangan
00:33,480 nito sa tubig.
00:34,810 Kaya karaniwang
00:35,780 inaalis ang tubig
00:36,760 sa palayan
00:37,550 mga pito hanggang
00:38,950 sampung araw
00:39,810 bago ang anihan.
00:41,120 Sa ganitong paraan,
00:42,480 nagkakaroon ng pagkakataong
00:43,920 matuyo at tumigas
00:45,260 ang ibabaw ng lupa.
00:46,950 Mas madaling makalakad
00:48,430 ang mga magsasaka.
00:49,540 At mas mababa
00:50,450 ang posibilidad
00:51,560 na lumubog
00:52,390 o mabaon sa putik
00:53,560 ang mga makinang pang-ani.
00:55,430 Pero kapag
00:56,140 masyadong maagang
00:57,310 pinatuyo ang palayan…
00:59,020 Posibleng maapektuhan
01:00,250 ang pagpuno ng
01:01,190 mga butil ng palay,
01:02,490 na maaaring
01:03,160 magpababa ng ani.
01:04,890 Kaya mahalaga
01:06,290 ang tamang tiyempo!
01:07,720 At dumating
01:08,880 ang araw ng anihan…
01:10,420 O, Mang Daks!
01:11,610 Paunahan tayong
01:12,560 matapos mag-ani!
01:14,600 Teka…
01:15,530 Bakit ayaw umandar?!
01:17,180 Hoy!
01:17,850 Lumulubog ang
01:18,830 makina ko!
01:19,630 Tulong!
01:20,500 Mang Daks!
```

## 6. Mapa ng production files

Lahat ng sumusunod ay relative sa Tagalog/13-Palay maliban kung nakalagay ang ibang folder.

- voice.mp3 ang master narration. Ang cues ay bawat simula sa segundo at teksto. Gamitin ang dash para sa pahinga. Kailangan ng huling boundary. Pinapalitan ng renderer ang Palay.srt mula sa cues, kaya doon itama ang spelling at oras.
- ../11-Pinya/acting.py at build.py ang upstream engine. Kailangan pati faces/, stripped/ at Barong.png. Gumagamit ang wrapper ng eksaktong string replacements. Kapag nag-AssertionError, ihambing ang source version sa wrapper. Huwag basta alisin ang checks.
- action_render.py ang V2 entry point. farm.py para sa set. action.py para sa rig, person, combine, scene, action at camera. Hanapin ang gate at hook kung timing ng tubig at opening ang babaguhin. sun.glsl at post para sa final look.
- bake_action.py gumagawa ng editable Palay-V2.blend na may camera at keyframes. Ang preview sa Blender ay maaaring iba ang lighting at tubig. Ang master ay Blender Python scene data na ni-render sa ModernGL at tinapos sa FFmpeg. Hindi ito full Cycles render. Ang tubig, putik at makina ay keyed animation. Estimated ang lip sync gamit ang salita at lakas ng audio, walang garantisadong phoneme alignment.
- action_graph.py at base.ass gumagawa ng demo.ass para sa flashback at educational graphics. finish_action.sh para sa compositing, puting subtitles at MP3. verify_action.py para sa frame count, haba, audio correlation at caption visibility. V1 lang ang main.py, motion.py, graph.py, final.sh, patch.sh at join.sh sa folder na ito.

## 7. Eksaktong reproduction sa Linux

Sa dating session, naka-install ang bpy 5.3.1, ModernGL 5.13.0, NumPy 2.5.5, Pillow 13.0.0. Kailangan din ng EGL/OpenGL, ffmpeg na may libass at libx264, ffprobe, fontconfig at Open Sans ExtraBold. I-check muna ang available versions at Python compatibility. Ang bpy ay Blender Python package. Hindi kailangang nakabukas ang Blender GUI. Kung wala ang dating virtualenv, maghanda ng compatible environment. Ang /dev/shm dito ay malaki. Sa maliit na shared memory, ilipat lahat ng temp paths sa iisang writable scratch folder sa working copy.

```bash
cd Tagalog/13-Palay
B=/workspace/scratch/lab/venv/bin/python
if [ ! -x "$B" ]; then B=python3; fi
"$B" -c 'import bpy,moderngl,numpy,PIL; print(bpy.app.version); print(moderngl.create_standalone_context(backend="egl").version_code)'
ffprobe -v error -show_entries format=duration voice.mp3
fc-match "Open Sans ExtraBold"
df -h . /dev/shm
export TMPDIR=/dev/shm
W=216 "$B" action_render.py 0 28 61 124 585 761 812 855 1498 1739 1820 1928 2134 2840 2921 3355 3560 4010 4317 4530
ls /dev/shm/ac*.jpg
```

Tingnan ang stills at mag-test muna ng galaw kung may malaking pagbabago. Ang preview sa ibaba ay raw, wala pang text o audio.

```bash
W=432 START=0 END=720 TARGET=/dev/shm/palay-preview.mp4 "$B" action_render.py
```

Para sa buong V2, patakbuhin mula sa parehong folder. Huwag pagsabayin ang iba pang production na gumagamit ng parehong output paths.

```bash
set -e
W=864 "$B" action_render.py
"$B" action_graph.py
bash finish_action.sh
"$B" verify_action.py
"$B" bake_action.py
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration,nb_frames /dev/shm/Palay-V2.mp4
```

Target na 4932 frames, 60 fps, 82.2 s, 1080×1920 H.264 at AAC. Ang W=864 ay 864×1536 bago ang Lanczos upscale. Para sa native resolution, subukan ang W=1080 kung kaya ng hardware at oras. Kung may existing master, gumawa ng bagong version name bago kumopya mula /dev/shm. Huwag magpadala ng pansamantalang path lang.

## 8. Kapag bagong episode

Gumawa ng bagong numbered folder at gumamit ng sariling filename para sa outputs. Kopyahin ang kailangan sa scripts, hindi ang lumang MP3 o final. I-update ang hardcoded na Palay paths, cue end, audio buffer at maximum sample index, frame count, camera keys, scene actions, graphics, bake markers at verification. Hanapin ang mga numerong 4932, 4931, 4940 at 84 sa wrappers. Gamitin ang bagong audio duration at fps, huwag paikliin ang recording para magkasya sa lumang frame count. Panatilihin ang relative Pinya dependency o gumawa ng hiwalay na shared library na may tests.

Sa bawat linya, i-block ang pose bago ang dahilan, ang mismong aksyon at epekto. Isabay ang unang kilos sa unang salita. Gumamit ng anticipation, bigat, foot contact, grip sa tools, follow-through, blink at reaction holds. Para sa lip sync, tingnan ang closed lips sa M/B/P, bilog na O/U, bukas na A, lapad ng E/I at pahinga. I-correct ang cues at mouth logic kapag mali. Ipakita muna ang totoong galaw bago gumamit ng diagram. Iwasang takpan ang mukha, kamay o captions.

## 9. QA at pag-deliver

- Panoorin nang naka-mute ang simula. Dapat may agad na tanong na nabubuo sa nakikita. Suriin ang transitions, prop contacts, paa, clipping ng katawan, shadows, hair, profile at buong ending. Pakinggan muli kasabay ng boses. Ang automated pixel check ay hindi pagsusuri ng bawat salita o bawat galaw.
- White Open Sans ExtraBold na may black outline, 2–4 salita hangga't kaya, bandang 80% ng frame at ligtas sa mobile UI. Para sa isang bagong topic, i-check ang spelling, accuracy at bilis ng pagbabasa.
- Ibigay ang direktang link sa MP4, optional na Blender file at MD. Iulat ang mga limitasyon. Kung SEO ang hiling, magbigay ng pamagat, maikling caption, relevant hashtags at tanong para sa comments. Kung thumbnail, gamitin ang aktuwal na scene, expressive reaction at maikling white/yellow headline sa itaas. Vertical para sa Reels, horizontal para sa YouTube long form.
- Ang creator ay may standing request para sa private repo backup. I-check ang git remote at private status, i-review ang diff at i-stage lamang ang intended files. I-update ang HANDOFF.md at README. Gumamit ng Git LFS para sa master at blend bago mag-add. Huwag isama ang tokens, unrelated raw footage o third-party tutorials.
- Sa bagong awtorisadong checkout, basahin muna ang Tagalog/Tools/enable-sync at sync-main. Ang sh Tagalog/Tools/enable-sync ay naglalagay ng local post-commit hook na nagpu-push ng main sa verified private origin. Hindi kasama ang hook sa clone. I-verify ang remote SHA, huwag mag-force push. Kapag walang authorization o may conflict, i-save ang local work at malinaw na sabihin ang status. Walang public upload na kasama sa production request.

## 10. Unang gagawin paglipat

I-check ang pinakahuling user feedback. Kung wala pang bagong feedback, buksan ang Masters/Palay-V2.mp4 at ikumpara ang unang walong segundo sa Palay.mp4. Itala kung kita ang pagbaon, kung nababasa ang flashback at kung umiintindi pa rin ang manonood kahit muted. Hintayin ang direksiyon ng creator bago palitan ang approved na VO. Kapag may partikular nang revision, gawin agad sa copy at panatilihin ang orihinal.

## QA ng unang V2 export

4932 frames, 82.200 s video, 82.207 s audio. VO correlation 0.99999 at 68 caption samples na pumasa sa pixel check. Sample frames ang sinuri, hindi bawat frame. Bandang 10 s, nasa paa at tilamsik ang tutok at bahagyang labas ang mukha ni Jose. Bandang 1.5 s halos buong screen ang putik bilang transition. Unahin itong tingnan kung may framing feedback.

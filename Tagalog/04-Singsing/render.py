from playwright.sync_api import sync_playwright
from pathlib import Path
import base64,subprocess
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 page=b.new_page()
 import re
 html=Path("board.html").read_text().replace("if(!location.search)play()","").replace("src=\"voice.mp3\"","")
 page.set_content(html.replace("imgs[key]=im","imgs[key]=im;im.src=embedded[key]").replace("<script>","<script>let embedded="+str({p.stem.replace("-",""):"data:image/png;base64,"+base64.b64encode(p.read_bytes()).decode() for p in Path("../../CastV2/PNG").glob("*/*.png") if p.stem.replace("-","") in html})+";"))
 page.evaluate('ready')
 ff=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','image2pipe','-framerate','8','-i','-','-i','voice.mp3','-vf',"fps=24,subtitles=Singsing.srt:force_style='FontName=Open Sans,FontSize=10,Bold=1,PrimaryColour=&H0000DDFF,Outline=1,MarginV=48'",'-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','faststart','Animatic.mp4'],stdin=-1)
 for i in range(2480):
  ff.stdin.write(base64.b64decode(page.evaluate("t=>{draw(t);return c.toDataURL('image/jpeg',.94).split(',')[1]}",i/8)))
 ff.stdin.close()
 assert ff.wait()==0

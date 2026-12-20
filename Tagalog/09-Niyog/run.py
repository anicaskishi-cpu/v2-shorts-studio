import os
arrays={}
for part in ["base","speech","grove","science","direction","wardrobe" if os.getenv("BUILD") else "final_scene"]:
 source=open(part+".py").read()
 exec(source)
print(ctx.info['GL_RENDERER'],flush=True)
if os.getenv('BUILD'):exec(open('project.py').read());sys.exit()
if sys.argv[1:]:
 for i in map(int,sys.argv[1:]):
  Image.frombytes('RGB',(w,h),picture(i)).transpose(Image.Transpose.FLIP_TOP_BOTTOM).save('tests/%04d.jpg'%i,quality=94)
else:
 for a in range(0,int(os.getenv('END',2711)),300):
  end=min(a+300,2711);file=f'segments/{w}-{a:04d}.mp4'
  if os.path.isfile(file) and subprocess.getoutput(f'ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 {file}')==str(end-a):continue
  before=time.time()
  pipe=subprocess.Popen(f'ffmpeg -loglevel error -y -f rawvideo -pixel_format rgb24 -video_size {w}x{h} -framerate 30 -i pipe:0 -vf vflip,setpts=PTS+{a}/30/TB,ass=Niyog.ass,setpts=PTS-STARTPTS -c:v libx264 -threads 3 -video_track_timescale 15360 -preset veryfast -crf 18 -pix_fmt yuv420p {file}'.split(),stdin=subprocess.PIPE)
  for i in range(a,end):
   pipe.stdin.write(picture(i))
   if i%60==59:print(i,round((time.time()-before)/(i-a+1),3),flush=True)
  pipe.stdin.close();assert pipe.wait()==0

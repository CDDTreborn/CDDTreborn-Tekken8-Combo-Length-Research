from pathlib import Path
Path("evidence").mkdir(exist_ok=True)
from routes import routes
from PIL import Image,ImageDraw
import subprocess,concurrent.futures,os,math
# exact sampler uses select from relative seek, preserve timestamp. 0.25s increments. 
def run(r):
 k,n,s,e,side=r
 cmd=['ffmpeg','-v','error','-ss',str(s),'-threads','2','-i',f'upload/{n}.mp4','-t',str(e-s),'-vf','select=not(mod(n\\,15)),scale=640:360','-fps_mode','passthrough','-pix_fmt','rgb24','-f','rawvideo','-']
 p=subprocess.Popen(cmd,stdout=subprocess.PIPE)
 frames=[]
 while True:
  b=p.stdout.read(640*360*3)
  if len(b)!=640*360*3: break
  im=Image.frombytes('RGB',(640,360),b);frames.append(im)
 if p.wait() != 0 or not frames: raise RuntimeError(f"Failed to decode {k}")
 # all heat and combo count crops; 8 columns 0.25s steps. include character name and gauge by side.
 out=Image.new('RGB',(8*156,math.ceil(len(frames)/8)*75),'#222222');d=ImageDraw.Draw(out)
 for i,im in enumerate(frames):
  x=i%8*156;y=i//8*75
  combo=im.crop((22,100,115,139) if side=='L' else (525,100,638,139))
  gauge=im.crop((140,36,305,52) if side=='L' else (335,36,500,52))
  d.text((x,y),f'{s+i*.25:.2f}',fill='white')
  out.paste(combo.resize((145,44)),(x,y+14));out.paste(gauge.resize((145,15)),(x,y+59))
 out.save(f'evidence/{k}_detail.jpg',quality=93)
 mid=frames[len(frames)//2];mid.save(f'evidence/{k}_mid.jpg')
 print(k,len(frames),flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:list(ex.map(run,routes))

from pathlib import Path
Path("evidence").mkdir(exist_ok=True)
from PIL import Image,ImageDraw
import sys,subprocess,concurrent.futures
def run(n):
 p=subprocess.Popen(['ffmpeg','-v','error','-threads','2','-i',f'upload/{n}.mp4','-vf','select=not(mod(n\\,120)),scale=640:360','-fps_mode','passthrough','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE)
 ims=[]
 while True:
  b=p.stdout.read(640*360*3)
  if len(b)!=640*360*3:break
  ims.append(Image.frombytes('RGB',(640,360),b))
 p.wait()
 for offset in range(0,len(ims),30):
  a=ims[offset:offset+30];out=Image.new('RGB',(1200,((len(a)+3)//4)*210),'#151515');d=ImageDraw.Draw(out)
  for j,im in enumerate(a):
   x=j%4*300;y=j//4*210
   d.text((x+3,y+1),f'{(offset+j)*2:03}s',fill='white')
   out.paste(im.resize((300,169)),(x,y+17))
   out.paste(im.crop((24,102,110,136)).resize((107,34)),(x,y+176))
   out.paste(im.crop((530,102,616,136)).resize((107,34)),(x+193,y+176))
  out.save(f'evidence/{n}_{offset//30}.jpg',quality=92)
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as e:list(e.map(run,range(11916,11922)))

from pathlib import Path
Path("evidence").mkdir(exist_ok=True)
import subprocess,concurrent.futures,math
from PIL import Image,ImageDraw
cases=[('A1',11916,39.5,41.1),('A2',11916,79.25,81.25),('A3',11918,58.2,60.4),('A4',11920,8.2,9.8),('A5',11920,55.5,57.2),('A6',11921,39.5,41.3),('A7',11921,81.8,83.6),('A8',11921,68.7,70.6)]
def run(r):
 k,n,s,e=r
 p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(s),'-threads','2','-i',f'upload/{n}.mp4','-t',str(e-s),'-vf','select=not(mod(n\\,6)),scale=320:180','-fps_mode','passthrough','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE)
 frames=[]
 while True:
  b=p.stdout.read(320*180*3)
  if len(b)!=320*180*3:break
  frames.append(Image.frombytes('RGB',(320,180),b))
 p.wait();out=Image.new('RGB',(1200,math.ceil(len(frames)/5)*152),'#222222');d=ImageDraw.Draw(out)
 for i,im in enumerate(frames):
  x=i%5*240;y=i//5*152;out.paste(im.resize((240,135)),(x,y+16));d.text((x+3,y+1),f'{s+i*.1:.2f}',fill='white')
 out.save(f'evidence/{k}.jpg')
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as e:list(e.map(run,cases))

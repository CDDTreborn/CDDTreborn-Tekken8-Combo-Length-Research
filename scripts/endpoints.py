from pathlib import Path
Path("evidence").mkdir(exist_ok=True)
from PIL import Image,ImageDraw
from routes import routes
import os,math
for group in range(0,len(routes),5):
 rs=routes[group:group+5]; out=Image.new('RGB',(1248,len(rs)*245),'#222222');d=ImageDraw.Draw(out)
 for j,(k,n,s,e,side) in enumerate(rs):
  p=f'evidence/{k}_detail.jpg'
  if not os.path.exists(p):continue
  im=Image.open(p);mid=Image.open(f'evidence/{k}_mid.jpg')
  y=j*245;d.text((0,y+3),f'{k} {n} {s}-{e} {side}',fill='white')
  # first two rows + last 3 rows compressed into one row each at every other sample, 8 samples each.
  num=math.ceil((e-s)*4)
  for row,inds in enumerate([list(range(0,min(16,num),2)),list(range(max(0,num-20),num,2))]):
   for i,idx in enumerate(inds):
    x=idx%8*156; yy=idx//8*75; a=im.crop((x,yy,x+156,yy+75))
    out.paste(a.resize((124,60)),(i*124,y+23+row*61))
  # gauge state each second across the entire route, small snippets, name portraits
  for i,idx in enumerate(range(0,num,4)):
   x=idx%8*156; yy=idx//8*75
   a=im.crop((x,yy+59,x+145,yy+74))
   out.paste(a.resize((42,9)),(i*42,y+150))
  out.paste(mid.crop((0,0,130,64)).resize((195,96)),(0,y+164))
  out.paste(mid.crop((510,0,640,64)).resize((195,96)),(205,y+164))
 out.save(f'evidence/endpoints{group//5}.jpg',quality=93)

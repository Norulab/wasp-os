import sys,types,math
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
fake=types.SimpleNamespace()
fake.system=fake.watch=fake.rtc=fake.bar=fake.EventMask=fake
fake.TOUCH=1
sys.modules['wasp']=sys.modules['fonts']=fake
fake.sans24=True
import atelier
def rgb(v):return (v>>11<<3,(v>>5&63)<<2,(v&31)<<3)
class Draw:
 def fill(self,c,x=0,y=0,w=240,h=240):
  assert 0<=x<x+w<=240 and 0<=y<y+h<=240,(x,y,w,h)
  if dr:dr.rectangle((x,y,x+w-1,y+h-1),fill=rgb(c))
 def line(self,x,y,x1,y1,w,c):
  p=(w-1)//2
  for u,v in [(x,y),(x1,y1)]:
   assert 0<=u-p<=240-w and 0<=v-p<=240-w,(u,v,w)
  if dr:dr.line((x,y,x1,y1),fill=rgb(c),width=w)
 def polar(self,x,y,a,r,s,w,c):
  a=math.radians(a)
  self.line(x+int(r*math.sin(a)),y-int(r*math.cos(a)),x+int(s*math.sin(a)),y-int(s*math.cos(a)),w,c)
 def set_color(self,c,bg):self.c=c
 def set_font(self,f):pass
 def string(self,s,x,y,width):
  if dr:dr.text((120,y+12),s,anchor='mm',fill=rgb(self.c),font=ImageFont.load_default(size=22))
fake.drawable=Draw()
fake.request_tick=lambda t:None
fake.request_event=lambda t:None
fake.get_localtime=lambda:(2026,12,20,h,m,0,6)
sheet=Image.new('RGB',(1200,720))
h,m=10,8
a=atelier.AtelierApp()
for i in range(15):
 im=Image.new('RGB',(240,240));dr=ImageDraw.Draw(im)
 if i==0:a.foreground()
 else:a.touch([5,201,101])
 assert a.face==i
 sheet.paste(im,(240*(i%5),240*(i//5)))
if '--preview' in sys.argv:sheet.save('preview.png')
dr=None
for i in range(15):
 a=atelier.AtelierApp(i)
 for h in range(24):
  for m in range(60):
   a.tick(1)
   assert a.sleep()
   a.wake()
print('21600 renders checked')
import ateliercfg
old=object()
fake.quick_ring=[old]
fake.app=old
def switch(x):
 fake.app=x
 if x is not old:x.foreground()
fake.switch=switch
for i in range(1,16):
 ateliercfg.start(i)
 assert fake.app.face==i-1 and len(fake.quick_ring)==2
 fake.app.touch([5,201,101])
 assert fake.app.face==i%15
 fake.app.touch([5,2,101])
 assert fake.app.face==i-1
ateliercfg.stop()
assert fake.app is old and fake.quick_ring==[old]
print('15 face switches, bidirectional taps and restoration passed')

"""Generate docs/img/cover.png (1731x909) with Pillow."""
import math, os
from PIL import Image, ImageDraw, ImageFont
W,H=1731,909
img=Image.new("RGB",(W,H),"#14301c")
d=ImageDraw.Draw(img)
for y in range(H):  # vertical gradient
    t=y/H; c=tuple(int(a+(b-a)*t) for a,b in zip((20,48,28),(27,94,32)))
    d.line([(0,y),(W,y)],fill=c)
# soil band
d.rectangle([0,H-170,W,H],fill="#4e342e"); d.rectangle([0,H-170,W,H-160],fill="#6d4c41")
for i in range(0,W,46):  # soil specks
    d.ellipse([i+8,H-120+(i*7%60),i+20,H-108+(i*7%60)],fill="#5d4037")
# sprout
cx=1330; base=H-165
pts=[]
for i in range(60):
    t=i/59; pts.append((cx+40*math.sin(t*2.2), base-t*330))
d.line(pts,fill="#66bb6a",width=16,joint="curve")
def leaf(x,y,ang,l,w,col):
    p=[]
    for i in range(41):
        t=i/40; s=math.sin(t*math.pi)*w
        p.append((t*l,-s))
    for i in range(40,-1,-1):
        t=i/40; s=math.sin(t*math.pi)*w
        p.append((t*l,s))
    ca,sa=math.cos(ang),math.sin(ang)
    d.polygon([(x+px*ca-py*sa,y+py*ca+px*sa) for px,py in p],fill=col)
tx,ty=pts[-1]
leaf(tx,ty,-0.5,210,58,"#81c784"); leaf(tx,ty,math.pi+0.5,190,52,"#43a047")
mx,my=pts[28]
leaf(mx,my,-0.2,150,40,"#a5d6a7"); leaf(mx,my,math.pi+0.25,140,38,"#2e7d32")
# frost dots / seeds
for x,y,r in [(1120,330,6),(1500,250,5),(1590,420,7),(1010,520,5),(1450,520,4)]:
    d.ellipse([x-r,y-r,x+r,y+r],fill="#c8e6c9")
def f(path,size,idx=0):
    try: return ImageFont.truetype(path,size,index=idx)
    except Exception: return ImageFont.load_default()
G="/System/Library/Fonts/Supplemental/Georgia Bold.ttf"; S="/System/Library/Fonts/Helvetica.ttc"
d.rectangle([90,160,102,420],fill="#f9a825")
d.text((130,150),"GRADES 7-8 ELECTIVE",font=f(S,30),fill="#f9a825")
d.text((130,210),"Growing",font=f(G,150),fill="white")
d.text((130,360),"Minnesota",font=f(G,150),fill="white")
d.text((134,560),"Agriculture & Sustainability",font=f(S,52),fill="#c8e6c9")
d.text((134,640),"Greenhouse science from seed to plate",font=f(S,34),fill="#a5d6a7")
os.makedirs("docs/img",exist_ok=True); img.save("docs/img/cover.png")
print("ok")

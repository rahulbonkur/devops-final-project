import os, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1120, 300
FRAMES = 48
def rgb(h):
    h=h.lstrip("#"); return tuple(int(h[i:i+2],16) for i in (0,2,4))
def mix(a,b,t): return tuple(int(a[i]*(1-t)+b[i]*t) for i in range(3))
def font(size,bold=False):
    paths=["/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
           "/usr/share/fonts/truetype/liberation2/LiberationMono-Bold.ttf"]
    for p in paths:
        try: return ImageFont.truetype(p,size)
        except: pass
    return ImageFont.load_default()
def gradient(t):
    c=[rgb(os.getenv("ACCENT1","#5EEAD4")),rgb(os.getenv("ACCENT2","#14B8A6")),rgb(os.getenv("ACCENT3","#818CF8"))]
    return mix(c[0],c[1],t*2) if t<.5 else mix(c[1],c[2],(t-.5)*2)
title=os.getenv("PROJECT_TITLE","PROJECT / SYSTEM")
eyebrow=os.getenv("PROJECT_EYEBROW","ENGINEERING")
subtitle=os.getenv("PROJECT_SUBTITLE","AUTOMATE  •  BUILD  •  DEPLOY")
random.seed(21)
particles=[(random.randint(650,1090),random.randint(25,260),random.uniform(1.2,3.4),random.uniform(0,math.tau)) for _ in range(54)]
frames=[]
for k in range(FRAMES):
    t=k/FRAMES
    base=Image.new("RGB",(W,H))
    px=base.load()
    for x in range(W):
        shift=(x/W + t*.24)%1
        col=mix((5,11,20),(13,25,39),x/W)
        glow=gradient(shift)
        strength=max(0,1-abs(x-(820+180*math.sin(t*math.tau)))/550)*.19
        col=tuple(int(col[i]*(1-strength)+glow[i]*strength) for i in range(3))
        for y in range(H): px[x,y]=col
    d=ImageDraw.Draw(base,"RGBA")
    for x in range(0,W,32): d.line((x,0,x,H),fill=(130,165,190,19),width=1)
    for y in range(0,H,32): d.line((0,y,W,y),fill=(130,165,190,19),width=1)
    # animated upper gradient beam
    bx=int((t*1.7%1)*W)
    d.line((bx-230,15,bx+230,15),fill=(*gradient(t),220),width=4)
    # animated scan sweep
    sx=int((t*1.5%1)*W)
    d.rectangle((sx,25,sx+3,H-24),fill=(*gradient(t),75))
    # radar / telemetry rings
    cx,cy=900,148
    for r,alpha in [(100,55),(72,90),(42,120)]:
        d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=(*gradient(t+r/300),alpha),width=2)
    d.arc((cx-102,cy-102,cx+102,cy+102),start=int(t*360),end=int(t*360+82),fill=(*gradient(t),245),width=5)
    d.arc((cx-75,cy-75,cx+75,cy+75),start=int(-t*480),end=int(-t*480+55),fill=(*gradient((t+.3)%1),230),width=3)
    # radar spokes and moving nodes
    for a in range(0,360,45):
        ang=math.radians(a)
        ex=cx+int(98*math.cos(ang)); ey=cy+int(98*math.sin(ang))
        d.line((cx,cy,ex,ey),fill=(120,160,185,42),width=1)
    for i,(x,y,r,phase) in enumerate(particles):
        xx=x+int(13*math.sin(t*math.tau+phase)); yy=y+int(8*math.cos(t*math.tau*1.4+phase))
        alpha=int(75+145*(.5+.5*math.sin(t*math.tau*2+phase)))
        col=gradient((t+i/len(particles))%1)
        d.ellipse((xx-r*2,yy-r*2,xx+r*2,yy+r*2),fill=(*col,alpha))
    # typography panel
    d.text((58,53),eyebrow.upper(),font=font(15,True),fill=(*gradient(t),255),stroke_width=0)
    d.text((56,101),title,font=font(39,True),fill=(248,251,255,255),stroke_width=1,stroke_fill=(10,20,32,255))
    d.text((59,163),subtitle,font=font(14,True),fill=(190,207,221,255))
    d.rounded_rectangle((58,218,355,257),radius=6,fill=(13,27,41,230),outline=(*gradient(t),220),width=2)
    d.text((75,231),"LIVE SYSTEM  /  PORTFOLIO",font=font(12,True),fill=(225,240,248,255))
    # lower animated status pulse
    pulse=int(100+155*(.5+.5*math.sin(t*math.tau*2)))
    d.ellipse((58,278,67,287),fill=(*gradient(t),pulse))
    d.text((78,276),"ENGINEERING IN MOTION",font=font(10,True),fill=(145,166,185,220))
    # frame glow accents
    d.line((0,H-3,W,H-3),fill=(*gradient(t),160),width=2)
    frames.append(base.convert("P",palette=Image.Palette.ADAPTIVE,colors=160))
frames[0].save("assets/project-cover.gif",save_all=True,append_images=frames[1:],duration=85,loop=0,optimize=True,disposal=2)
# footer GIF: animated spectrum rail, traveling signal packets, and status pulse
fw,fh=1120,100; foot=[]
for k in range(24):
    t=k/24
    im=Image.new("RGB",(fw,fh),(8,14,23)); d=ImageDraw.Draw(im,"RGBA")
    for x in range(fw):
        c=gradient((x/fw+t*.6)%1)
        d.line((x,49,x,51),fill=(*c,95),width=1)
    d.rounded_rectangle((1,1,fw-2,fh-2),radius=10,outline=(100,130,155,65),width=1)
    for i in range(22):
        x=int((i*59+t*fw*1.3)%fw)
        c=gradient((t+i/22)%1)
        d.ellipse((x-3,44,x+3,56),fill=(*c,230))
    d.text((fw//2,17),"SYSTEMS  /  AUTOMATION  /  ENGINEERING",font=font(13,True),fill=(230,239,247,255),anchor="mt")
    d.text((fw//2,70),"RAHUL BONKUR  •  BUILT TO RUN",font=font(10,True),fill=(*gradient(t),245),anchor="mt")
    foot.append(im.convert("P",palette=Image.Palette.ADAPTIVE,colors=128))
foot[0].save("assets/project-footer.gif",save_all=True,append_images=foot[1:],duration=95,loop=0,optimize=True,disposal=2)

"""Paper-label captions and end card over the rendered frames. post.py tall|wide framesdir out.mp4 [from-to]"""
import sys,subprocess,os,math,glob
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import random
T=sys.argv[1]=='tall'; DIR=sys.argv[2]; OUT=sys.argv[3]; W,H=(1080,1920) if T else (1920,1080)
R=range(246) if len(sys.argv)<5 or "," in sys.argv[4] else range(*map(int,sys.argv[4].split("-")))
FT=lambda s:ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf',s)
def strip(txt,size,bg,fg,rot,seed,pad=(34,20)):
    f=FT(size); b=f.getbbox(txt); w,h=b[2]-b[0]+2*pad[0],int(size*1.02)+2*pad[1]; r=random.Random(seed); m=26
    im=Image.new('RGBA',(w+2*m,h+2*m)); k=3; pts=[]
    big=Image.new('L',(im.width*k,im.height*k)); n=max(6,w//60)
    for i in range(n+1): pts.append(((m+w*i/n)*k,(m+r.uniform(-3,3))*k))
    for i in range(0,n+1): pts.append(((m+w-w*i/n)*k,(m+h+r.uniform(-3,3))*k))
    ImageDraw.Draw(big).polygon(pts,fill=255); mask=big.resize(im.size,Image.LANCZOS)
    sh=Image.new('RGBA',im.size,(30,12,0,0)); sh.putalpha(mask.filter(ImageFilter.GaussianBlur(9)).point(lambda v:int(v*.5)))
    out=Image.new('RGBA',im.size); out.alpha_composite(sh,(0,7)); p=Image.new('RGBA',im.size,bg+(255,)); p.putalpha(mask); out.alpha_composite(p)
    ImageDraw.Draw(out).text((m+pad[0]-b[0],m+h/2),txt,font=f,fill=fg+(255,),anchor='lm'); return out.rotate(rot,Image.BICUBIC,expand=True)
CR,INK,OR=(255,250,238),(35,22,12),(226,86,26)
# start, end, lines [(text, style)], centre tall (x,y), centre wide
CAP=[(-8,29,['Where finished','apps live.'],(540,300),(520,430)),(31,56,['This one\'s been','packed for months.'],(540,300),(520,430)),
(87,107,['First, it looks for','secret keys.'],(540,290),(560,430)),(112,131,['Then it makes','a page.'],(540,290),(500,430)),(134,155,['A video.'],(540,330),(480,430)),(159,179,['And the posts.'] if T else ['And the','posts.'],(540,290),(400,430)),
(193,209,['One got out.'],(540,400),(960,170)),(213,246,['Who\'s next?'],(540,400),(960,170))]
END=['side-launch','free skill for Claude Code','github.com/rakoo04/side-launch']
def pop(k): return [.62,1.1,.97,1.][k] if k<4 else 1.
cache={}
def lab(txt,size,bg,fg,rot,seed):
    q=(txt,size,bg,rot,seed)
    if q not in cache: cache[q]=strip(txt,size,bg,fg,rot,seed)
    return cache[q]
def place(im,l,cx,cy,s):
    if s!=1: l=l.resize((int(l.width*s),int(l.height*s)),Image.LANCZOS)
    im.alpha_composite(l,(int(cx-l.width/2),int(cy-l.height/2)))
def frame(f):
    im=Image.open(f'{DIR}/{f:04}.jpg').convert('RGBA')
    if im.size!=(W,H): im=im.resize((W,H),Image.LANCZOS)
    j=f//4%3
    for a,b,ls,ct,cw in CAP:
        if not a<=f<b: continue
        cx,cy=ct if T else cw; sz=(100 if len(ls)>1 else 124) if T else (84 if len(ls)>1 else 108); step=sz*1.36
        for i,t in enumerate(ls):
            k=f-a-i*3
            if k<0: continue
            place(im,lab(t,sz,CR,INK,[-1.6,1.3,-1][i]+[0,.5,-.4][j],i*7+j),cx+(-12 if i==0 else 14)*(len(ls)>1),cy+(i-(len(ls)-1)/2)*step,pop(k))
    if f>=222:
        # end labels sit on the front of the drawer
        ys=(1310,1432,1528) if T else (745,868,966); zs=(124,54,50) if T else (104,46,42)
        for i,t in enumerate(END):
            k=f-222-i*2
            if k>=0: place(im,lab(t,zs[i],OR if i==0 else CR,CR if i==0 else INK,[-1,.8,-.5][i]+[0,.4,-.3][j]*.6,40+i*3+j),W/2,ys[i],pop(k))
    return im.convert('RGB')
if OUT.endswith('.jpg'): 
    fs=[frame(f) for f in map(int,sys.argv[4].split(','))] if ',' in sys.argv[4] else None
else:
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','12','-i','-']+(['-i','mix.wav','-c:a','aac','-b:a','192k'] if len(sys.argv)<5 else [])+['-vf','scale=out_color_matrix=bt709:out_range=tv','-r','24','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
    for f in R: p.stdin.write(frame(f).tobytes())
    p.stdin.close(); sys.exit(p.wait())
if OUT.endswith('.jpg'):
    c=5; w=400 if T else 640; h=w*H//W; r=-(-len(fs)//c); sh=Image.new('RGB',(c*(w+6),r*(h+6)))
    for i,im in enumerate(fs): sh.paste(im.resize((w,h),Image.LANCZOS),(i%c*(w+6),i//c*(h+6)))
    sh.save(OUT,quality=90)

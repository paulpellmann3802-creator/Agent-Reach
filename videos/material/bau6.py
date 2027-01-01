from PIL import Image,ImageDraw,ImageFont
import subprocess,glob
W,H,F=1080,1920,30; D=16.6
FT=[f for f in glob.glob('/usr/share/fonts/truetype/google-fonts/**/*.ttf',recursive=True) if 'LilitaOne' in f] or [f for f in glob.glob('/usr/share/fonts/truetype/google-fonts/**/*.ttf',recursive=True) if 'Baloo' in f or 'Poppins-Black' in f or 'Poppins-Bold' in f]; FT=FT[0]; print(FT)
# Datei, Start im Clip, von, bis, Fokus x, Zoom. Beutezug: abgeben oder weiter sammeln? Nur Aufnahmen aus dem Beutezug
S=[('clip327',10.22,0,.6,.17,1.15),('clip327',10.2,.6,1.2,.66,1.1),('clip327',9.75,1.2,2.1,.5,1.0),('clip327',10.3,2.1,2.6,.19,1.3),('clip327',10.05,2.6,3.135,.72,1.2),
('clip327',6.5,3.135,4.5,.5,1.0),('clip327',8.5,4.5,5.814,.5,1.0),('clip327',11.0,5.814,6.55,.84,1.35),('clip327',2.9,6.55,7.652,.62,1.5),
('clip327',11.85,7.652,8.75,.42,1.0),('clip327',8.0,8.75,9.95,.58,1.25),('clip327',10.1,9.95,10.84,.8,1.35),('clip327',10.15,10.84,11.579,.17,1.35),
('clip327',12.1,11.579,12.5,.45,1.1),('clip327',9.95,12.5,13.358,.5,1.25),('clip327',7.3,13.358,14.9,.5,1.0),('clip327',9.2,14.9,16.6,.5,1.0)]
G=(255,255,255);Y=(255,214,64)
T=[(0,1.5,'So viele Truhen!',Y),(1.5,3.135,'Nimm alles mit!',Y),(3.135,5.814,'Der Beutezug in meinem Roblox-Spiel',G),(5.814,7.652,'Wo ist der Haken?',Y),(7.652,8.75,'Überall Gegner',G),(8.75,9.95,'Ein Jäger',G),(9.95,11.579,'Und ein Schatz ist verflucht',G),(11.579,13.358,'Den will ich!',Y),(13.358,16.6,'Beute abgeben oder weiter sammeln?',G)]
def txt(t,c,sz,breit):
    f=ImageFont.truetype(FT,sz);z=[];a=''
    for w in t.split():
        if a and f.getlength((a+' '+w).strip())>breit: z.append(a);a=w
        else:a=(a+' '+w).strip()
    z.append(a);h=int(sz*1.15);im=Image.new('RGBA',(W,h*len(z)+50),(0,0,0,0));d=ImageDraw.Draw(im)
    for i,l in enumerate(z): d.text((W/2,20+i*h),l,font=f,fill=c,anchor='ma',stroke_width=11,stroke_fill=(18,20,48))
    return im
TI=[txt(t,c,100,900) for _,_,t,c in T]
FUSS=txt('Lootwave Islands · Roblox · ab 16',G,54,1000)
def lesen(n,start,dauer,fx,z):
    ch=816/z;cw=ch*9/16;x=int(1328*fx-cw/2)
    vf=f'fps=30,crop={int(cw)//2*2}:{int(ch)//2*2}:{x}:{int((816-ch)/2)},scale={W}:{H}:flags=lanczos,eq=saturation=1.12:contrast=1.04,unsharp=5:5:0.5'
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(start),'-i',n+'.mp4','-t',str(dauer+.2),'-an','-vf',vf,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    r=[]
    while True:
        b=p.stdout.read(W*H*3)
        if len(b)<W*H*3: break
        yield b
out=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-preset','medium','-crf','19','-maxrate','9M','-bufsize','18M','-pix_fmt','yuv420p','-movflags','+faststart','../lootwave-06-bild.mp4'],stdin=subprocess.PIPE)
n=0;letzt=None
for f,st,a,b,fx,z in S:
    g=lesen(f,st,b-a,fx,z)
    while n/F<b-1e-6:
        letzt=next(g,letzt);t=n/F;im=Image.frombytes('RGB',(W,H),letzt)
        for i,(u,v,_,_) in enumerate(T):
            if u<=t<v:
                q=TI[i];e=min(1,(t-u)/.12)
                if e<1:r=.8+.2*e;q=q.resize((int(W*r),int(q.height*r)))
                im.paste(q,((W-q.width)//2,300),q)
        if t>=13.358: im.paste(FUSS,(0,1330),FUSS)
        out.stdin.write(im.tobytes());n+=1
out.stdin.close();out.wait()

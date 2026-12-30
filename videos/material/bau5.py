from PIL import Image,ImageDraw,ImageFont
import subprocess,glob
W,H,F=1080,1920,30; D=16.0
FT=[f for f in glob.glob('/usr/share/fonts/truetype/google-fonts/**/*.ttf',recursive=True) if 'LilitaOne' in f] or [f for f in glob.glob('/usr/share/fonts/truetype/google-fonts/**/*.ttf',recursive=True) if 'Baloo' in f or 'Poppins-Black' in f or 'Poppins-Bold' in f]; FT=FT[0]; print(FT)
# Datei, Start im Clip, von, bis, Fokus x, Zoom. Antwort auf einen Vorschlag: Finanzamt-Boss (gibt es noch nicht im Spiel)
S=[('clip332',21.0,0,1.5,.6,1.0),('clip332',18.9,1.5,3.11,.5,1.0),('clip333',1.0,3.11,4.1,.5,1.2),('clip332',2.4,4.1,5.1,.5,1.0),
('clip327',7.6,5.1,6.58,.5,1.0),('clip332',26.0,6.58,7.6,.55,1.0),('clip332',15.6,7.6,9.0,.5,1.0),('clip332',22.0,9.0,10.59,.6,1.0),
('clip332',4.3,10.59,11.8,.5,1.0),('clip327',9.8,11.8,12.9,.45,1.0),('clip333',8.6,12.9,14.0,.45,1.15),('clip332',24.6,14.0,16.0,.5,1.0)]
G=(255,255,255);Y=(255,214,64)
T=[(0,3.11,'Bau einen Finanzamt-Boss in dein Roblox-Spiel!',Y),(3.11,5.1,'Das wurde wirklich vorgeschlagen',G),(5.1,6.58,"Gibt's den schon?",Y),(6.58,7.6,'Noch nicht!',G),(7.6,10.59,'Bisher wartet hier die Panzerkröte',G),(10.59,11.8,'Und was macht der dann?',Y),(11.8,14.0,'Die Hälfte deiner Beute?!',G),(14.0,16.0,'Welchen Angriff soll er haben?',Y)]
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
out=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-preset','medium','-crf','19','-maxrate','9M','-bufsize','18M','-pix_fmt','yuv420p','-movflags','+faststart','../lootwave-05-bild.mp4'],stdin=subprocess.PIPE)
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
        if t>=11.8: im.paste(FUSS,(0,1330),FUSS)
        out.stdin.write(im.tobytes());n+=1
out.stdin.close();out.wait()

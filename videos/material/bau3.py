from PIL import Image,ImageDraw,ImageFont
import subprocess,glob
W,H,F=1080,1920,30; D=17.0
FT=[f for f in glob.glob('/usr/share/fonts/truetype/google-fonts/**/*.ttf',recursive=True) if 'LilitaOne' in f] or [f for f in glob.glob('/usr/share/fonts/truetype/google-fonts/**/*.ttf',recursive=True) if 'Baloo' in f or 'Poppins-Black' in f or 'Poppins-Bold' in f]; FT=FT[0]; print(FT)
# Datei, Start im Clip, von, bis, Fokus x, Zoom
S=[('c332',15.7,0,2.1,.5,1.0),('c332',3.0,2.1,4.16,.5,1.0),('c332',18.6,4.16,6.08,.5,1.0),
('c332',5.2,6.08,7.3,.5,1.0),('c332',7.2,7.3,8.6,.5,1.0),('c333',1.2,8.6,9.5,.5,1.15),('c333',8.3,9.5,10.75,.5,1.15),
('c333',15.6,10.75,12.08,.5,1.0),('c332',23.0,12.08,14.08,.5,1.0),('c327',7.0,14.08,17.0,.5,1.0)]
G=(255,255,255);Y=(255,214,64)
T=[(0,1.7,'Ich hab geschlafen,',G),(1.7,4.16,'und meine KI hat mein Spiel weitergebaut!',G),(4.16,6.08,'Was? Zeig mal!',Y),(6.08,8.6,'Dämonennacht mit 10 Wellen',G),(8.6,10.75,'Labyrinth voller Fallen',G),(10.75,12.08,'Und eine Rangliste!',G),(12.08,14.08,'Welcher Boss kommt als Nächstes?',Y),(14.08,15.3,'Das entscheidest du!',G),(15.3,17,"Schreib's in die Kommentare",G)]
def txt(t,c,sz,breit):
    f=ImageFont.truetype(FT,sz);z=[];a=''
    for w in t.split():
        if a and f.getlength((a+' '+w).strip())>breit: z.append(a);a=w
        else:a=(a+' '+w).strip()
    z.append(a);h=int(sz*1.15);im=Image.new('RGBA',(W,h*len(z)+50),(0,0,0,0));d=ImageDraw.Draw(im)
    for i,l in enumerate(z): d.text((W/2,20+i*h),l,font=f,fill=c,anchor='ma',stroke_width=11,stroke_fill=(18,20,48))
    return im
TI=[txt(t,c,100,900) for _,_,t,c in T]
def lesen(n,start,dauer,fx,z):
    ch=816/z;cw=ch*9/16;x=int(1328*fx-cw/2)
    vf=f'fps=30,crop={int(cw)//2*2}:{int(ch)//2*2}:{x}:{int((816-ch)/2)},scale={W}:{H}:flags=lanczos,eq=saturation=1.12:contrast=1.04,unsharp=5:5:0.5'
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(start),'-i',n+'.mp4','-t',str(dauer+.2),'-an','-vf',vf,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    r=[]
    while True:
        b=p.stdout.read(W*H*3)
        if len(b)<W*H*3: break
        yield b
out=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-preset','medium','-crf','19','-maxrate','9M','-bufsize','18M','-pix_fmt','yuv420p','-movflags','+faststart','lootwave-03-bild.mp4'],stdin=subprocess.PIPE)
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
        out.stdin.write(im.tobytes());n+=1
out.stdin.close();out.wait()

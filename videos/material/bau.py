from PIL import Image,ImageDraw,ImageFont
import subprocess,glob
W,H,F=1080,1920,30
fs=glob.glob('/usr/share/fonts/truetype/google-fonts/**/*.ttf',recursive=True)
def fo(n):
    for f in fs:
        if n in f: return f
FT=fo('LilitaOne') or fo('Baloo') or fo('Poppins-Black') or fo('Poppins-Bold'); print(FT)
S=[('nach1',0,2.2,.5,.55,1,1.12,''),('n2',2.2,4.32,.5,.6,1.0,1.15,''),
('n4',4.32,6.32,.5,.68,1.9,2.2,''),
('n3',6.32,7.2,.52,.6,1.0,1.06,''),('vor1',7.2,8.3,.5,.55,1,1.05,'VORHER'),('vor2',8.3,9.3,.5,.55,1,1.05,'VORHER'),('nach1',9.3,10.3,.5,.55,1,1.08,'JETZT'),('n1',10.3,11.28,.42,.55,1,1.08,'JETZT'),
('n6',11.28,13.52,.49,.62,1.2,1.45,''),
('n1',13.52,14.35,.22,.55,1,1.08,'Strand'),('n2',14.35,15.15,.5,.55,1,1.08,'Bonbon'),('n3',15.15,15.95,.3,.55,1,1.08,'Pilzwald'),('n4',15.95,16.75,.68,.55,1,1.08,'Kristall'),('tor',16.75,18.0,.5,.55,1,1.3,''),('n5',18.0,18.7,.5,.62,1.3,1.5,''),('n6',18.7,19.84,.49,.6,1.5,1.9,'BOSS'),
('n5',19.84,21.2,.3,.55,1,1.08,''),('n3',21.2,23.0,.5,.62,1.4,1.55,''),('nach1',23.0,24.9,.5,.55,1.05,1.15,''),('n2',24.9,27.0,.5,.62,1.2,1.35,'')]
G=(255,255,255);Y=(255,214,64)
T=[(0,2.1,'Ich baue mein eigenes Roblox-Spiel.',G),(2.1,4.3,'Und ich kann gar nicht programmieren!',G),(4.32,6.3,'Hä? Wie geht das denn?',Y),
(6.32,7.2,'Mit KI.',G),(7.2,9.3,'So sah meine Welt vorher aus.',G),(9.3,11.28,'Und so sieht sie jetzt aus!',G),(11.28,13.5,"Wow! Und worum geht's?",Y),
(13.52,15.15,'Du reist auf 7 Inseln,',G),(15.15,16.4,'sammelst Münzen',G),(16.4,18.0,'und kämpfst dich durch Dungeons.',G),(18.0,19.84,'Am Ende wartet immer ein Boss.',G),(19.84,21.2,'Und was fehlt noch?',Y),
(21.2,22.5,'Das sagst du mir!',G),(22.5,24.6,'Schreib deine Idee in die Kommentare.',G),(24.6,27,'Die beste versuche ich einzubauen.',G)]
IM={s[0]:Image.open(s[0]+'.jpg').convert('RGB') for s in S}
def txt(t,c,sz,breit):
    f=ImageFont.truetype(FT,sz);z=[];a=''
    for w in t.split():
        if f.getlength((a+' '+w).strip())>breit: z.append(a);a=w
        else:a=(a+' '+w).strip()
    z.append(a);h=int(sz*1.15);im=Image.new('RGBA',(W,h*len(z)+50),(0,0,0,0));d=ImageDraw.Draw(im)
    for i,l in enumerate(z): d.text((W/2,20+i*h),l,font=f,fill=c,anchor='ma',stroke_width=11,stroke_fill=(18,20,48))
    return im
TI=[txt(t,c,96,900) for _,_,t,c in T]; SI={s[7]:txt(s[7],G,74,900) for s in S if s[7]}
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart','stumm.mp4'],stdin=subprocess.PIPE)
for n in range(int(26.9*F)):
    t=n/F
    s=next(x for x in S if x[1]<=t<x[2]); k=(t-s[1])/(s[2]-s[1]); im=IM[s[0]]; w,h=im.size
    z=s[5]+(s[6]-s[5])*k; ch=h/z; cw=ch*W/H
    x=min(max(s[3]*w-cw/2,0),w-cw); y=min(max(s[4]*h-ch/2,0),h-ch)
    fr=im.resize((W,H),Image.LANCZOS,box=(x,y,x+cw,y+ch))
    if s[7]: q=SI[s[7]]; fr.paste(q,(0,1420),q)
    for i,(a,b,_,_) in enumerate(T):
        if a<=t<b:
            q=TI[i]; e=min(1,(t-a)/.12)
            if e<1: r=.8+.2*e; q=q.resize((int(W*r),int(q.height*r)))
            fr.paste(q,((W-q.width)//2,330),q)
    p.stdin.write(fr.tobytes())
p.stdin.close();p.wait()

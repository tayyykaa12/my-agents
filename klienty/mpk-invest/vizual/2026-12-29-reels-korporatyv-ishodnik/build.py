# Reels mpk-invest: корпоратив 29.12. Монтаж из фото и видео директора, без звука (трек «Корпоратив» ВІА Кіп'яток добавить в Instagram)
import subprocess,os
D=os.path.dirname(os.path.abspath(__file__));os.chdir(D);os.makedirs('seg',exist_ok=True)
F=30
def run(a): subprocess.run(['ffmpeg','-v','error','-y']+a,check=True)
def photo(i,src,d,fit=False,z=1):
    n=int(d*F)
    if fit:  # горизонтальное фото: размытый фон + кадр по ширине
        vf=f"split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:3,eq=brightness=-0.08[bg];[b]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2,zoompan=z='1+0.0015*on':d={n}:s=1080x1920:fps={F}"
    else:
        vf=f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,zoompan=z='{z}+0.0018*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1920:fps={F}"
    run(['-loop','1','-i',src,'-vf',vf+',format=yuv420p','-frames:v',str(n),'-r',str(F),f'seg/{i:02d}.mp4'])
def vid(i,src,ss,d):
    run(['-ss',str(ss),'-i',src,'-t',str(d),'-an','-vf',f'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps={F},eq=saturation=1.08,format=yuv420p',f'seg/{i:02d}.mp4'])
P=[('v','src/v2.mov',4.0,2.2),('p','src/f3.jpg',1.0),('v','src/v1.mov',2.0,1.5),('p','src/f1.jpg',1.0),('v','src/v2.mov',8.0,1.5),('p','src/f2.jpg',1.0),
('pf','src/f8.jpg',1.0),('v','src/v1.mov',14.0,1.5),('p','src/f5.jpg',1.0),('p','src/f7.jpg',1.0),('v','src/v2.mov',36.0,2.0),('p','src/f4.jpg',.8),('p','src/f6.jpg',.8),
('v','src/v1.mov',20.0,1.5),('v','src/v2.mov',46.0,2.3),('p','src/f3.jpg',3.4)]
for i,s in enumerate(P):
    if s[0]=='v': vid(i,s[1],s[2],s[3])
    else: photo(i,s[1],s[2],fit=s[0]=='pf')
open('seg/list.txt','w').write(''.join(f"file '{i:02d}.mp4'\n" for i in range(len(P))))
run(['-f','concat','-safe','0','-i','seg/list.txt','-c','copy','seg/all.mp4'])
T=sum(s[-1] for s in P);fs=T-3.4
run(['-i','seg/all.mp4','-loop','1','-i','hook.png','-loop','1','-i','fin.png','-f','lavfi','-i','anullsrc=r=44100:cl=stereo',
'-filter_complex',f"[1]format=rgba,fade=in:st=0.15:d=0.25:alpha=1,fade=out:st=2.0:d=0.2:alpha=1[h];[2]format=rgba,fade=in:st={fs}:d=0.4:alpha=1[f];[0][h]overlay=0:0:enable='lt(t,2.2)'[a];[a][f]overlay=0:0:enable='gte(t,{fs})'[o]",
'-map','[o]','-map','3:a','-t',str(T),'-c:v','libx264','-crf','22','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-shortest','-movflags','+faststart','../2026-12-29-reels-korporatyv/reels-korporatyv-2026-12-29.mp4'])
print('T',T)

# фон + слои -> MP4 1080x1920 в ../2026-12-tyzhden-4-storis/
import subprocess,os,sys
D=os.path.dirname(os.path.abspath(__file__)); M=os.path.abspath(D+'/../..'); OUT=os.path.abspath(D+'/../2026-12-tyzhden-4-storis')
COL="hue=s=0.12,eq=brightness=-0.05:contrast=1.06"
S={ # id: (type, src, dur, top_h, ss)
'08-12_1':('photo','img/zyma-13.jpg',6,1920,0),
'08-12_2':('top','img/IMG_5353-foto-pisok.jpg',9,768,0),
'08-12_3':('topv',M+'/video/IMG_5356.mov',15,960,1),
'08-12_4':('flat','',15,0,0),
'08-12_5':('photo','img/zyma-02-blur.jpg',7,1920,0),
'08-12_6':('flat','',6,0,0),
'10-12_1':('flat','',6,0,0),
'10-12_2':('flat','',7,0,0),
'10-12_3':('top','img/zyma-09.jpg',15,864,0),
'10-12_4':('flat','',15,0,0),
'10-12_5':('top','img/zyma-10.jpg',12,760,0),
'10-12_6':('flat','',8,0,0)}
def run(i):
    t,src,d,h,ss=S[i]; src=src if src.startswith('/') else D+'/'+src
    base=['-f','lavfi','-t',str(d),'-i','color=c=0x1C1C1C:s=1080x1920:r=30']
    if t=='flat': inp=base; f='[0:v]null[bg]'; k=1
    elif t=='photo':
        inp=['-loop','1','-t',str(d),'-i',src]; k=1
        f=f"[0:v]scale=1188:2112:force_original_aspect_ratio=increase,crop=1188:2112,scale=w='1188*(1+0.04*t/{d})':h=-2:eval=frame,crop=1080:1920,fps=30,{COL},setsar=1[bg]"
    elif t=='top':
        inp=base+['-loop','1','-t',str(d),'-i',src]; k=2
        f=f"[1:v]scale=1188:{int(h*1.1)}:force_original_aspect_ratio=increase,crop=1188:{int(h*1.1)},scale=w='1188*(1+0.04*t/{d})':h=-2:eval=frame,crop=1080:{h},fps=30,{COL},setsar=1[p];[0:v][p]overlay=0:0[bg]"
    else:
        inp=base+['-ss',str(ss),'-t',str(d),'-i',src]; k=2
        f=f"[1:v]scale=1080:{h}:force_original_aspect_ratio=increase,crop=1080:{h},fps=30,{COL},setsar=1[p];[0:v][p]overlay=0:0:eof_action=repeat[bg]"
    L=D+f'/layers/{i}.png'; Q=D+f'/layers/{i}_q.png'
    if os.path.exists(Q):
        inp+=['-loop','1','-t',str(d),'-i',Q,'-loop','1','-t',str(d),'-i',L]
        f+=f";[bg][{k}:v]overlay=0:0:enable='lt(t,2.4)'[a];[{k+1}:v]format=rgba,fade=in:st=2:d=0.4:alpha=1[l];[a][l]overlay=x=0:y='if(lt(t,2),20,if(lt(t,2.4),20-50*(t-2),0))',format=yuv420p[v]"
    else:
        inp+=['-loop','1','-t',str(d),'-i',L]; f+=f";[bg][{k}:v]overlay=0:0,format=yuv420p[v]"
    subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',f,'-map','[v]','-t',str(d),'-r','30','-c:v','libx264','-crf','20','-preset','medium','-movflags','+faststart','-an',f'{OUT}/{i}.mp4'],check=True)
    print(i,'ok')
for i in (sys.argv[1:] or S): run(i)

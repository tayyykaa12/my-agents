import json,subprocess,os,sys
D=os.path.dirname(os.path.abspath(__file__));os.chdir(D)
names={'r1':'r1-grechka-vareniky','r2':'r2-luna-plechi','r3':'r3-komu-pidiyde','r4':'r4-poperek-prysid','r5':'r5-kviz-yaytse-syr','r6':'r6-grechka-grudka'}
for k,n in names.items():
    st=json.load(open(n+'.starts.json'));ins=[];flt=[]
    for i,s in enumerate(st):
        ins+=['-i',f'vo/{k}_{i}.wav'];ms=int((s+0.15)*1000)
        flt.append(f'[{i+1}:a]aresample=44100,adelay={ms}|{ms},apad[a{i}]')
    f=';'.join(flt)+';'+''.join(f'[a{i}]' for i in range(len(st)))+f'amix=inputs={len(st)}:normalize=0,loudnorm=I=-16:TP=-1.5,aformat=channel_layouts=stereo[a]'
    cmd=['ffmpeg','-y','-v','error','-i',f'out/{n}-bez-golosu.mp4']+ins+['-filter_complex',f,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',f'out/{n}-ozvuchka.mp4']
    subprocess.run(cmd,check=True);print(n)

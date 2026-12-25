import json,subprocess,sys,numpy as np
R='02_SAN_XUAT/Ho_So_Toi_Pham/'
for lg,f,m in (('vi','timeline_s_t49.json','Tap49/xuat_ban/Tap49_master.wav'),('en','timeline_s_EN_t49.json','Tap49_EN/xuat_ban/Tap49_EN_master.wav'),('ja','timeline_s_JA_t49.json','Tap49_JA/xuat_ban/Tap49_JA_master.wav')):
    raw=subprocess.run(['ffmpeg','-v','error','-i',R+m,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout
    x=np.frombuffer(raw,dtype='<f4'); sr=16000
    db=lambda a,b: 20*np.log10(np.sqrt(np.mean(x[int(a*sr):int(b*sr)]**2))+1e-9)
    it=json.load(open('.work/'+f,encoding='utf-8'))['items']
    bad_s=[];bad_e=[]
    for k,s in enumerate(it):
        if db(s['start']+0.05,s['start']+0.45)<-33: bad_s.append((s['id'],round(db(s['start']+0.05,s['start']+0.45))))
        # câu kết thúc: 0.4 s trước end phải có tiếng, sau end 0.1–0.4 nên yếu hơn
        if db(s['end']-0.5,s['end']-0.1)<-33: bad_e.append((s['id'],round(db(s['end']-0.5,s['end']-0.1))))
    print(lg,'câu vào muộn (đầu câu im):',len(bad_s),bad_s[:12],'| cuối câu im (end quá muộn):',len(bad_e),bad_e[:12])

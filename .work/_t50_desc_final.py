# Cập nhật mô tả Tập 50: mốc chương thật + đính chính lời kể (đối chiếu bản tuyên án 28/02/2014)
import re
from pathlib import Path
R = Path('../02_SAN_XUAT/Ho_So_Toi_Pham')
C = {
'Tap50/mo_ta.txt': (['00:22','07:03','14:46','21:27','28:55'],'🎬 NỘI DUNG','⏱ MỐC CHƯƠNG','⚖️ KẾT QUẢ','''📌 ĐÍNH CHÍNH SO VỚI LỜI KỂ TRONG VIDEO
• Ông John Rogers 56 tuổi khi bị tấn công, không phải 68.
• Dennehy nhận tội từ ngày 18/11/2013, trước khi phiên tòa xét xử các đồng phạm mở vào năm 2014.
• Tòa kết luận Layton giúp Dennehy vì bị mê hoặc, không phải vì sợ hãi.

''','xuat_ban/mo_ta.txt'),
'Tap50_EN/description_EN.txt': (['00:22','06:16','13:29','19:26','25:56'],"🎬 WHAT'S INSIDE",'⏱ CHAPTERS','⚖️ THE SENTENCES','''📌 CORRECTIONS TO THE NARRATION
• John Rogers was 56 when he was attacked, not 68.
• Dennehy pleaded guilty on November 18, 2013, before her co-defendants' trial opened in 2014.
• The judge found that Layton helped Dennehy out of fascination, not fear.

''','xuat_ban/mo_ta_EN.txt'),
'Tap50_JA/description_JA.txt': (['00:22','08:01','16:53','24:21','32:14'],'🎬 今回の構成','⏱ チャプター','⚖️ 判決','''📌 動画内の説明についての訂正
• 襲撃当時のジョン・ロジャース氏の年齢は、68歳ではなく56歳です。
• デネヒーが罪を認めたのは2013年11月18日で、共犯者らの公判が2014年に始まる前のことです。
• 判事は、レイトンが手を貸した理由を、恐怖ではなく魅了されたためと認定しました。

''','xuat_ban/mo_ta_JA.txt')}
for f,(ts,old,new,anchor,corr,out) in C.items():
    p=R/f; t=p.read_text(encoding='utf-8')
    if old in t:
        t=t.replace(old,new+'\n00:00 '+('イントロ' if 'JA' in f else 'Intro'))
        it=iter(ts); t=re.sub(r'^(Hồi \d ·|Act \d ·|第\d幕 ·)',lambda m:next(it)+' '+m.group(1),t,flags=re.M)
        t=t.replace(anchor,corr+anchor,1)
    assert len(t)<=5000
    p.write_text(t,encoding='utf-8',newline='\n'); (p.parent/out).write_text(t,encoding='utf-8',newline='\n')
    print(f,len(t)); print(t[t.index(new):t.index(anchor)])

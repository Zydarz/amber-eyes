# Thử Tập 54 đoạn 2.03 (Chuyên gia): câu ngắn hiện tại / gộp 2 câu mỗi lượt đọc, giữ nguyên chữ / viết nối thành câu ~30 từ
import sys, json, wave, hashlib, numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); R = Path(__file__).parent.parent; W = R / '.work'
O = R / '02_SAN_XUAT/Ho_So_Toi_Pham/Tap54/nghe_duyet/thu_cau_dai'
d = json.load(open(W / 'timeline_s_t54.json')); L = [s for s in (d.get('sentences') or d.get('items') or d.get('lines')) if s['id'].startswith('2.03#')]
T = [s['text'] for s in L]; print(len(T), 'câu gốc')
B = [' '.join(T[i:i + 2]) for i in range(0, len(T), 2)]
C = ["Trong khoa học hành vi, người ta phân biệt thủ đoạn gây án, tức là những gì thủ phạm làm để đạt mục đích và tránh bị phát hiện, với dấu ấn tâm lý.",
 "Dấu ấn là những gì vượt quá mức cần thiết, phản ánh một nhu cầu bên trong, và trong vụ này, mức độ che giấu cực đoan khiến nhiều người nghĩ đến một dấu ấn.",
 "Có thể đó là nhu cầu kiểm soát, hoặc tính cưỡng chế muốn mọi thứ phải theo trật tự, nhưng cũng có thể đơn giản là nỗi sợ bị bắt lớn đến mức hắn làm mọi cách để xóa liên hệ với mình.",
 "Hai cách giải thích ấy dẫn đến hai chân dung rất khác nhau, và khi chưa bắt được thủ phạm, không ai có quyền khẳng định cách nào đúng."]
from mlx_audio.tts.utils import load
m = load("bosonai/higgs-audio-v3-tts-4b"); w = R / 'assets/voice_ref_voxcpm2_pad150/C_NEW_alto-brisk_t03_PAD150.wav'
codes = m.encode_reference_audio(str(w)); rt = w.with_suffix('.txt').read_text(encoding='utf-8').strip(); sr = 24000
def trim(x):
    h = 480; v = 20 * np.log10(np.sqrt((x[:len(x) // h * h].reshape(-1, h) ** 2).mean(1)) + 1e-9); i = np.where(v > -45)[0]; return x[max(0, i[0] - 3) * h:(i[-1] + 6) * h]
def out(name, seg, gap):
    y = np.concatenate([np.concatenate([s, np.zeros(int(gap * sr))]) for s in seg]); y = y / np.abs(y).max() * .7
    f = wave.open(str(O / name), 'wb'); f.setnchannels(1); f.setsampwidth(2); f.setframerate(sr); f.writeframes((y * 32767).astype(np.int16).tobytes()); f.close()
    print(name, len(seg), 'lượt đọc', round(len(y) / sr, 1), 's', [round(len(s) / sr, 1) for s in seg], flush=True)
def gen(t, tag):
    s = int(hashlib.sha256(f'{tag}|{t}'.encode()).hexdigest()[:8], 16); r = m.generate(text=t, ref_audio_codes=codes, ref_text=rt, temperature=.8, top_p=.95, seed=s, fade_in_ms=30., fade_out_ms=15.)
    r = list(r)[0]; assert r.sample_rate == sr; return trim(np.array(r.audio, dtype=np.float32).reshape(-1))
a = []
for s in L:
    e, k = s['id'].split('#'); f = wave.open(str(W / f'audio_s_higgs_t54/s2_03_{int(k):02d}.wav')); a.append(trim(np.frombuffer(f.readframes(f.getnframes()), np.int16) / 32768))
out('A_hien_tai.wav', a, .65); out('B_gop_2_cau_giu_nguyen_chu.wav', [gen(t, 'B') for t in B], .75); out('C_viet_noi_cau_dai.wav', [gen(t, 'C') for t in C], .75)

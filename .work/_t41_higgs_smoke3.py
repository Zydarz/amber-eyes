import time, pathlib
from mlx_audio.tts.utils import load as load_higgs
from mlx_audio.audio_io import write as audio_write
ROOT=pathlib.Path('.').resolve(); ref=ROOT/'assets/voice_ref_voxcpm2/H.wav'; txt=(ROOT/'assets/voice_ref_voxcpm2/H.txt').read_text(encoding='utf-8').strip()
t0=time.time(); m=load_higgs('bosonai/higgs-audio-v3-tts-4b'); print('load',round(time.time()-t0,1))
t0=time.time(); codes=m.encode_reference_audio(str(ref)); print('encode',round(time.time()-t0,1))
for i,t in enumerate(['Đây là một câu thử nghiệm ngắn để kiểm tra giọng đọc.','Trong suốt nhiều thế kỷ, chiếc áo blouse trắng của người thầy thuốc luôn được nhân loại tôn vinh như biểu tượng thiêng liêng của lòng trắc ẩn và sự cứu rỗi.','Bà Kathleen Grundy, tám mươi mốt tuổi, từng là Thị trưởng đáng kính của thị trấn Hyde.']):
    t0=time.time(); res=list(m.generate(text=t,ref_audio_codes=codes,ref_text=txt,temperature=0.8,top_p=0.95,seed=12345+i,fade_in_ms=30.0,fade_out_ms=15.0)); print(i,'gen',round(time.time()-t0,1),'dur',getattr(res[0],'audio_duration','?'))

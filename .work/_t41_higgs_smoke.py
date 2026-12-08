import time, wave, pathlib, numpy as np
from mlx_audio.tts.utils import load as load_higgs
from mlx_audio.audio_io import write as audio_write
ROOT=pathlib.Path('.').resolve()
ref=ROOT/'assets/voice_ref_voxcpm2/H.wav'
txt=(ROOT/'assets/voice_ref_voxcpm2/H.txt').read_text(encoding='utf-8').strip()
t0=time.time(); m=load_higgs('bosonai/higgs-audio-v3-tts-4b'); print('load',round(time.time()-t0,1),'s')
t0=time.time(); codes=m.encode_reference_audio(str(ref)); print('encode',round(time.time()-t0,1),'s')
t0=time.time(); res=list(m.generate(text='Đây là một câu thử nghiệm ngắn để kiểm tra giọng đọc.',ref_audio_codes=codes,ref_text=txt,temperature=0.8,top_p=0.95,seed=12345,fade_in_ms=30.0,fade_out_ms=15.0)); print('gen',round(time.time()-t0,1),'s')
out=ROOT/'.work/_t41_smoke.wav'; audio_write(str(out),res[0].audio,res[0].sample_rate)
with wave.open(str(out),'rb') as w: print('wav',w.getnframes()/w.getframerate(),'s',w.getframerate(),'Hz')

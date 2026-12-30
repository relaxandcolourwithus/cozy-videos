# Spricht lines.json ein, prueft jede Zeile per Spracherkennung, waehlt den besten Versuch.  Optional: einzelne IDs als Argumente
import sherpa_onnx as so,numpy as np,glob,difflib,re,json,sys,soundfile as sf,os
H=os.environ['MEME_HOME'];EP=os.environ['EP'];J=json.load(open(EP+'/lines.json'));LG=J['lang']
D=glob.glob(H+'/dl/sherpa-onnx-super*')[0];W=H+'/dl/sherpa-onnx-whisper-small/small-'
tts=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(duration_predictor=D+'/duration_predictor.int8.onnx',text_encoder=D+'/text_encoder.int8.onnx',vector_estimator=D+'/vector_estimator.int8.onnx',vocoder=D+'/vocoder.int8.onnx',tts_json=D+'/tts.json',unicode_indexer=D+'/unicode_indexer.bin',voice_style=D+'/voice.bin'),num_threads=2)))
asr=so.OfflineRecognizer.from_whisper(encoder=W+'encoder.int8.onnx',decoder=W+'decoder.int8.onnx',tokens=W+'tokens.txt',language=LG,num_threads=2)
def gen(t,sid,sp):
    c=so.GenerationConfig();c.sid=sid;c.speed=sp;c.num_steps=12;c.extra={'lang':LG};a=tts.generate(t,c);return np.array(a.samples,dtype=np.float32),a.sample_rate
def hear(x,sr):
    s=asr.create_stream();z=np.zeros(int(sr*.3),np.float32);s.accept_waveform(sr,np.concatenate([z,x,z]));asr.decode_stream(s);return s.result.text
n=lambda s:re.sub('[^a-zäöüß ]','',s.lower()).strip()
os.makedirs(EP+'/vo',exist_ok=True);p=EP+'/vo/d.json';o=json.load(open(p)) if os.path.exists(p) else {}
for id,s,t,sp in J['lines']:
    if sys.argv[1:] and id not in sys.argv[1:]: continue
    best=None
    for k in range(3):
        x,sr=gen(t,s,sp*(1+.02*(k-1)));i=np.where(np.abs(x)>.02)[0];x=x[max(0,i[0]-900):i[-1]+2500]
        h=hear(x,sr);v=difflib.SequenceMatcher(None,n(t),n(h)).ratio()
        if best is None or v>best[0]: best=(v,x,h)
        if v>.99: break
    sf.write(f'{EP}/vo/{id}.wav',best[1],sr);o[id]=len(best[1])/sr;print(id,round(o[id],2),round(best[0],2),best[2],'' if best[0]>.85 else '  <-- PRUEFEN',flush=True)
    json.dump(o,open(p,'w'))

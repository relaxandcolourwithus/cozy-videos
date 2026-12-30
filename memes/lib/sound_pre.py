import json,os,numpy as np,soundfile as sf
from scipy.signal import resample_poly,butter,sosfilt
EP=os.environ['EP']; SR=44100; D=json.load(open(EP+'/vo/d.json'))
N=int(END*SR)
vo=np.zeros(N); env={}
rng=np.random.default_rng(3)
for k,s in S.items():
    x,_=sf.read(EP+f'/vo/{k}.wav'); 
    r=np.sqrt(np.convolve(x**2,np.ones(1200)/1200,'same')); x=x/np.sqrt((x[np.abs(x)>.02]**2).mean())*.17
    x=np.tanh(x*1.3)/1.15
    if k in('gk','gk2'): x*=.75
    i=int(s*SR); vo[i:i+len(x)]+=x[:N-i]
    e=[]; r=r/np.percentile(r,95)
    for f in range(int(len(x)/SR*30)+1): e.append(round(float(min(1,r[min(len(r)-1,int((f+.5)*SR/30))])),3))
    env[k]=e
json.dump(dict(S=S,D=D,env=env,END=END),open(EP+'/time.json','w'))
fx=np.zeros(N); T=lambda d:np.arange(int(d*SR))/SR
def add(b,t,x,g=1):
    i=int(t*SR); x=x[:max(0,N-i)]; b[i:i+len(x)]+=x*g
def tone(fr,d): return np.sin(2*np.pi*np.cumsum(fr)/SR)
def whistle(t0,g=.13):
    a=T(.38); f=900+1300*(a/.38)**1.5; add(fx,t0,tone(f,0)*np.sin(np.pi*a/.38)**.5,g)
    a=T(.62); f=np.where(a<.22,1100+1100*a/.22,2200-1400*((a-.22)/.4)); add(fx,t0+.48,tone(f,0)*np.sin(np.pi*a/.62)**.5,g)
def pop(t,f=500): a=T(.12); add(fx,t,tone(f+900*np.exp(-a*40),0)*np.exp(-a*35),.4)
def noise(d,lo,hi): return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),rng.standard_normal(int(d*SR)))
def whoosh(t,g=.35): x=noise(.35,400,3500); add(fx,t,x*np.sin(np.pi*T(.35)/.35)**2,g)
def boing(t): a=T(.6); add(fx,t,tone(170+130*np.exp(-a*3)+45*np.sin(2*np.pi*13*a),0)*np.exp(-a*5),.35)
def scratch(t):
    a=T(.42); f=700+600*np.sin(2*np.pi*4.5*a); add(fx,t,(noise(.42,500,5000)*.5+.5*np.sign(tone(f,0))*.4)*np.abs(np.sin(2*np.pi*4.5*a))**.5*np.exp(-a*2.5),.3)
def sting(t,notes,d=1.0,g=.10):
    a=T(d); x=0
    for f in notes:
        for h in range(1,7): x=x+np.sin(2*np.pi*f*h*a*(1+.0008*h))/h
    add(fx,t,x*np.minimum(1,a*60)*np.exp(-a*2.8),g)
def ding(t,f=1319,g=.15): a=T(.9); add(fx,t,(np.sin(2*np.pi*f*a)+.4*np.sin(2*np.pi*f*2.76*a))*np.exp(-a*6),g)
mu=np.zeros(N); bpm=124; b=60/bpm
def pl(t,f,g,d=.28): a=T(d); add(mu,t,(np.sin(2*np.pi*f*a)+.5*np.sin(4*np.pi*f*a)+.25*np.sin(6*np.pi*f*a))*np.exp(-a*14)*np.minimum(1,a*400),g)
ch=[(131,[523,659,784]),(110,[440,523,659]),(87,[440,523,698]),(98,[494,587,784])]
def music(t0,t1):
    k=0; t=t0
    while t<t1-.05:
        bas,no=ch[(k//4)%4]
        pl(t,bas*(1 if k%2==0 else 1.5),.16)
        for n in no: pl(t+b/2,n,.045)
        if k%4 in(0,3): pl(t+b/4*3,no[(k*2)%3]*2,.04)
        add(mu,t+b/2,noise(.04,5000,12000)*np.exp(-T(.04)*90),.05)
        t+=b;k+=1

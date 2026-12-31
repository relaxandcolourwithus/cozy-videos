import os; L=os.environ['MEME_HOME']+'/lib/'
S=dict(k1=.2,n1=3.75,n2=7.05,f1=8.75,n3=11.75,f2=13.7,k2=16.35,f3=18.75,k3=21.05,k4=23.15,f4=24.95,n4=25.0,k5=26.75,q=29.6)
END=33.0
exec(open(L+'sound_pre.py').read())
def thump(t,g=.9): a=T(.5); add(fx,t,tone(45+110*np.exp(-a*18),0)*np.exp(-a*7),g); add(fx,t,noise(.5,80,2500)*np.exp(-a*13),g*.6)
def slide(t,d,f0,f1,g=.12): a=T(d); add(fx,t,tone(f0+(f1-f0)*a/d,0)*np.sin(np.pi*a/d)**.4,g)
scratch(2.45); ding(2.75,1760,.12); boing(3.1)
for i in range(22): a=T(.12); add(fx,3.2+i*.105,tone(130+25*(i%2)+500*np.exp(-a*40),0)*np.exp(-a*35),.4 if i<5 else .14)
whoosh(3.15,.5); whoosh(4.5,.12)
slide(5.12,.38,500,1500)
thump(5.5,1.1); sting(5.5,[98,104],.9,.12)
slide(6.15,.6,1200,350)
thump(6.75,.5); 
for i in range(3): thump(6.85+i*.14,.18)
whoosh(8.55); whoosh(11.35); pop(11.6,400); ding(11.65,988,.1)
whoosh(13.45,.25); pop(16.1,500); boing(16.12); whoosh(18.45,.25); ding(19.3,1319,.1)
for i in range(3): add(fx,20.72+i*.13,noise(.06,1200,6000)*np.exp(-T(.06)*50),.25)
for i,f in enumerate((784,988,1175,1568)): ding(22.7+i*.08,f,.08)
sting(24.55,[110,131,156],1.0,.1); whoosh(24.75); 
whoosh(26.45,.3); pop(27.75,500); pop(27.95,650); boing(28.15); scratch(28.75); pop(29.3,300); pop(31,500); ding(31.05,1760,.1)
music(0,2.4); music(8.6,11.2); music(13.5,15.9); music(18.5,24.4); music(26.5,28.7); music(29.4,32.6)
exec(open(L+'sound_post.py').read())

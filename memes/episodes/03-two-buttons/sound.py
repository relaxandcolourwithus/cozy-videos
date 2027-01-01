import os; L=os.environ['MEME_HOME']+'/lib/'
S=dict(g1=.2,g2=3.85,c1=5.85,s1=8.6,g3=11.6,c2=13.45,g4=15.4,m1=18.35,g5=22.55,s2=24.1,c3=25.85,m2=27.75,c4=29.6,q=31.1)
END=34.3
exec(open(L+'sound_pre.py').read())
def thump(t,g=.9): a=T(.5); add(fx,t,tone(45+110*np.exp(-a*18),0)*np.exp(-a*7),g); add(fx,t,noise(.5,80,2500)*np.exp(-a*13),g*.6)
def slide(t,d,f0,f1,g=.12): a=T(d); add(fx,t,tone(f0+(f1-f0)*a/d,0)*np.sin(np.pi*a/d)**.4,g)
def alarm(t): a=T(.34); add(fx,t,np.sign(tone(np.where(a<.17,880,660),0))*np.minimum(1,(.34-a)*40),.06)
def tick(t): a=T(.04); add(fx,t,np.sin(2*np.pi*2100*a)*np.exp(-a*130),.2)
for i in range(7): tick(.1+i*.5)
for i in range(9): thump(3.7+i*.21,.16)            # Herzklopfen
slide(3.6,.5,500,900,.08)
whoosh(5.45); pop(5.7,500)
whoosh(8.0,.25); slide(8.1,.5,420,260,.12); boing(8.35)
ding(11.35,988,.09); whoosh(11.2,.25); whoosh(13.3,.4)
slide(15.1,1.75,200,900,.05)
whoosh(16.75,.5); thump(17.0,1.2); sting(17.0,[98,104],.9,.12); ding(17.02,1760,.12)
for t in (17.5,18.0,21.25): alarm(t)
for i in range(12): pop(19.9+i*.13,300+90*(i%4)) if i<11 else None
thump(21.68,.6); whoosh(21.55,.5); ding(21.8,1319,.1)
for i in range(24): pop(21.9+i*.155,140+25*(i%2)) if i%1==0 else None
whoosh(25.5,.35); scratch(25.55)
slide(27.3,.4,200,700,.14); thump(27.66,.45); ding(27.7,1319,.12)
for i in range(6): thump(28.7+i*.3,.18)
sting(30.6,[131,156,185],1.5,.13); pop(31.05,300); pop(32.3,500); ding(32.35,1760,.1)
music(0,3.5); music(5.7,8.0); music(11.3,15.0); music(21.8,25.5); music(31.1,33.9)
exec(open(L+'sound_post.py').read())

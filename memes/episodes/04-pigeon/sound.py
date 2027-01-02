import os; L=os.environ['MEME_HOME']+'/lib/'
S=dict(p1=.35,b1=3.1,p2=6.3,h1=9.3,r1=12.4,p3=14.9,r2=17.5,p4=20.3,t1=23.1,b2=25.4,q=27.6)
END=31.0
exec(open(L+'sound_pre.py').read())
def thump(t,g=.9): a=T(.5); add(fx,t,tone(45+110*np.exp(-a*18),0)*np.exp(-a*7),g); add(fx,t,noise(.5,80,2500)*np.exp(-a*13),g*.6)
def chirp(t,f=3200,g=.045):
    for i in range(3): a=T(.09); add(fx,t+i*.12,tone(f+900*np.sin(np.pi*a/.09)+i*150,0)*np.sin(np.pi*a/.09),g)
def coo(t,g=.16):
    for dt,d,f in((0,.22,330),(.26,.5,400),(.8,.3,320)): a=T(d); add(fx,t+dt,tone(f+25*np.sin(np.pi*a/d)+10*np.sin(2*np.pi*24*a),0)*np.sin(np.pi*a/d)**.6,g)
def flap(t,d,n,g=.16):
    for i in range(n): x=noise(.09,200,1800); add(fx,t+i*d/n,x*np.sin(np.pi*T(.09)/.09),g)
for t,f in((.05,3200),(1.7,3600),(6.0,3000),(8.3,3500),(11.9,3300),(14.2,3700),(17.1,3100)): chirp(t,f)
ding(1.5,1568,.07)
scratch(2.72); thump(2.86,.5); flap(3.0,2.8,20,.05)
whoosh(5.85,.3); pop(7.15,500)
whoosh(8.9,.35); pop(9.1,350); sting(9.05,[98,104],.7,.09); ding(11.0,988,.07)
whoosh(11.75,.3); whoosh(14.4,.4); ding(15.0,1568,.13); pop(14.85,700)
whoosh(17.15,.25); flap(17.7,1.75,15,.2); thump(19.5,.45); boing(19.55); coo(21.05)
sting(22.2,[131,165,196],1.1,.12); coo(22.25,.1)
thump(26.3,.3); sting(26.25,[110,117],.8,.1)
whoosh(26.95,.4); pop(27.6,300); pop(28.7,500); ding(28.85,1760,.1)
music(0,2.7); music(5.95,8.9); music(11.7,17.1); music(19.9,22.0); music(27.1,30.7)
exec(open(L+'sound_post.py').read())

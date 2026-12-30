# Startzeiten der Dialogzeilen (s), Gesamtlaenge, Effekte, Musik
import os; L=os.environ['MEME_HOME']+'/lib/'
S=dict(g1=2.9,m1=5.45,g2=8.65,g3=10.5,k1=14.0,k2=17.3,m2=19.35,g4=22.0,k3=22.85,m3=25.7,m4=29.5,gk=30.75,gk2=30.8,q=33.0)
END=36.4
exec(open(L+'sound_pre.py').read())
whistle(.12); 
for t,f in((.12,420),(.4,520),(.7,360)): pop(t,f)
scratch(2.35)
whoosh(5.3); boing(5.35); whoosh(8.5,.2); ding(9.2,1760); whoosh(10.35)
for i in range(6): whoosh(11.2+i*.33,.12)
whoosh(13.8)
sting(17.15,[110,131,156]); sting(18.45,[98,117,139],1.2,.12)
whoosh(18.9); 
a=T(.5); add(fx,18.95,tone(700-900*a,0)*np.exp(-a*3),.10)
ding(23.5,1047); ding(23.62,1319)
for i in range(8): pop(23.75+i*.22,150+20*(i%2))
for i in range(4):   # Grillen
    for j in range(3): a=T(.045); add(fx,24.9+i*.55+j*.07 if i<2 else 27.55+(i-2)*.4+j*.07,np.sin(2*np.pi*4300*a)*np.sin(np.pi*a/.045),.06)
for i,f in enumerate((784,988,1175,1568)): ding(28.35+i*.09,f,.09)
whoosh(29.05); boing(29.1); whistle(29.95-.9+.0,.0)
whoosh(30.55); sting(31.75,[131,156,185],1.7,.13); pop(31.75,300)
music(0,2.35); music(5.4,17.0); music(23.4,24.7); music(28.4,31.7); music(32.9,36.0); pop(32.75,300); pop(34.4,500); ding(34.45,1760,.1)
exec(open(L+'sound_post.py').read())

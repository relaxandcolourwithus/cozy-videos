ST.ich.lab=['ME'];ST.st.lab=['MY','TAXES'];ST.ka.lab=['CAT VIDEOS','AT 3 A.M.'];ST.mi.lab=['A LITTLE','NAP'];
function frame(t){c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;
 if(t<2.85){
  const z=key(t,[[0,1.0],[2.4,1.06]],x=>x),jol=t>2.35?sin(t*70)*9*(1-A(t,2.35,.4)):0,cam={x:962+jol,y:590,z};street(cam);
  inC(cam,()=>{const l=s=>back(A(t,s,.2));
   fig('st',{t,x:596,y:GY,bd:-1,hd:1,m:.75,mw:.75,eye:1.25,pr:12,px:1,brow:1,bup:.5,lab:l(.7)*.88,aR:[140,-300],aL:[-125,-330],prop:'papers',lean:.03,noblink:1});
   fig('ich',{t,x:882,y:GY,bd:-1,hd:1,hx:18,hy:6,tilt:.13,lean:.1,whis:t<1.35,smile:1,eye:1.15,px:1,heart:t>.55,bup:.8,blush:1,lab:l(.12),aL:[-178,-296],aR:[115,-270],noblink:1});
   fig('ka',{t,x:1296+t*5,y:GY+45,s:1.04,bd:1,hd:.75,smile:1,lid:.3,walk:.6,ph:1.0+t*3,lab:l(.4)*.78,aR:[130,-440],prop:'phone',aL:[-120,-280],noblink:1})});
  for(let i=0;i<3;i++){const u=t*1.1-i*.22;if(u>0&&u<1.5)note(640+u*130+i*20,650-i*46-sin(u*5)*26,1.1,1.5-u)}
  sfx('YOU KNOW THIS ONE.',540,265,-.03,1,104,'#fff');sfx('BUT WHAT HAPPENED NEXT?',540,405,-.03,A(t,.95),92,'#ffd23f');
 }else if(t<5.35){
  burst('#ff5a5f','#ff7b6b',t);const cam={x:0,y:-590,z:key(t,[[2.85,1.2],[3.05,1.62],[5.3,1.74]])};const m=talk(t,['g1']),sk=sin(t*60)*5*m;
  const o={t,x:-20+sk,y:0,bd:1,hd:.9,m,brow:1,eye:1.05,px:.9,red:.35,vein:1,aR:[165,-560],aL:[-150,-300],lean:.05+m*.03,tilt:m*.05};inC(cam,()=>fig('st',o));
  bubble(['EXCUSE ME?!','Did you just','look at HER?!'],560,300,...top(cam,o,110,140),shown(t,'g1'),{fs:74});
 }else if(t<8.52){
  burst('#ffd23f','#ffe07a',t);const cam={x:0,y:-580,z:1.6},m=talk(t,['m1']);const hd=key(t,[[5.35,1],[5.62,-1]],back);const lo=t>6.6;
  const o={t,x:40,y:0,bd:-1,hd,hx:-10,m,brow:-1,bup:.5,eye:1.2,pr:11,px:lo?sin(t*9)*.9:-.9,py:lo?-1:0,sweat:1,shrug:.7+.3*sin(t*9),aL:lo?[-225,-750+sin(t*14)*14]:[-190,-420],aR:[190,-420],tilt:sin(t*7)*.04,noblink:1};inC(cam,()=>fig('ich',o));
  bubble(t<6.45?['What? No!']:['I was just checking','the WEATHER!'],540,300,...top(cam,o,20,190),t<6.45?shown(t,'m1'):Math.min(A(t,6.45),shown(t,'m1')),{fs:74});
 }else if(t<10.32){
  const cam={x:0,y:key(t,[[8.9,-580],[9.25,-680]]),z:key(t,[[8.9,1.5],[9.25,2.0]])};burst('#39c5bb','#62d9cf',t);const o={t,x:0,y:0,bd:1,hd:.6,smile:1,eye:1,px:-.4,py:-.6,wig:t>9.15?1:0,aR:[165,-420],prop:'phone',bup:.6,lab:0};inC(cam,()=>fig('ka',o));
  bubble(["The weather doesn't",'have CAT EARS!'],520,270,-60,640,shown(t,'g2'),{fs:74});
  sfx('MEOW?',540,1480,-.08,A(t,9.3),170,'#ffd23f');
 }else if(t<13.85){
  burst('#8a5cc0','#a279d4',t);const cam={x:0,y:-590,z:key(t,[[10.32,1.45],[13.8,1.7]])},m=talk(t,['g3']);
  for(let i=0;i<16;i++){const u=((t-10.6)*.5+i/16)%1;if(t<10.7+i*.1)continue;c.save();c.translate((i%2?60:830)+rnd(i)*190,2050-u*2300);c.rotate(sin(t*3+i)*.7);c.scale(1.15,1.15);poly(c,[[-62,-82],[62,-82],[62,82],[-62,82]],'#fff',6);c.fillStyle='#d43d5e';c.fillRect(-59,-79,118,38);c.fillStyle='#fff';c.font='28px Anton';c.textAlign='center';c.textBaseline='middle';c.fillText(['JAN','FEB','MAR','APR','MAY','JUN','JUL','AUG','SEP','OCT','NOV','DEC'][i%12],0,-59);c.fillStyle=INK;c.font='62px Anton';c.fillText(String(1+Math.floor(rnd(i+3)*28)),0,20);c.restore()}
  const o={t,x:-20,y:0,bd:1,hd:.85,m,brow:.8,eye:1.05,px:.9,red:.2,aR:[180+sin(t*16)*16*m,-450],prop:'papers',aL:[-190,-560-m*40],tilt:sin(t*8)*.05*m,vein:1};inC(cam,()=>fig('st',o));
  const s2=12.35;bubble(t<s2?['Since JANUARY you','keep telling me:']:['“Tomorrow, babe!','Tomorrow!”'],560,290,...top(cam,o,110,140),t<s2?shown(t,'g3'):Math.min(A(t,s2),shown(t,'g3')),{fs:80});
 }else if(t<17.2){
  burst('#ff8a3c','#ffa35f',t);const cam={x:0,y:-590,z:key(t,[[13.85,1.45],[17.1,1.7]])},m=talk(t,['k1']);const o={t,x:30,y:0,bd:-1,hd:key(t,[[13.85,1],[14.1,-.9]],back),m,brow:.7,eye:1.05,px:-.8,aL:[-185,-520+sin(t*12)*14*m],prop:'phone',aR:[150,-300],wig:.4*m,tilt:-sin(t*8)*.04*m};inC(cam,()=>fig('ka',o));
  const s2=15.25;bubble(t<s2?['Hold up!','He told ME:']:['“Just ONE','more video!”'],540,280,...top(cam,o,0,185),t<s2?shown(t,'k1'):Math.min(A(t,s2),shown(t,'k1')),{fs:t<s2?72:84});
 }else if(t<18.95){
  c.fillStyle='#141036';c.fillRect(0,0,W,H);for(let i=0;i<70;i++){c.fillStyle=`rgba(255,255,220,${.4+.5*Math.abs(sin(t*3+i))})`;c.beginPath();c.arc(rnd(i)*W,rnd(i+77)*H*.7,2+rnd(i+5)*4,0,7);c.fill()}ell(c,930,620,80,80,'#fff3b0',0);ell(c,968,598,72,72,'#141036',0);
  const cam={x:0,y:-640,z:key(t,[[17.2,1.7],[18.9,1.95]])},m=talk(t,['k2']);const o={t,x:0,y:0,bd:-1,hd:-.7,m,brow:1,eye:1.1,px:-.5,pr:13,noblink:1,lab:0,aL:[-120,-250]};inC(cam,()=>fig('ka',o));
  const g=c.createLinearGradient(0,H,0,500);g.addColorStop(0,'rgba(80,220,255,.45)');g.addColorStop(1,'rgba(80,120,255,0)');c.fillStyle=g;c.fillRect(0,0,W,H);
  sfx('03:00',540,330,-.05,A(t,17.4),320,(t*4%1)<.75?'#ff3b4e':'#a3182c');bubble(['That was at','THREE A.M.!'],540,1470,480,1225,shown(t,'k2',.5),{fs:78});
 }else if(t<21.6){
  const cam={x:960,y:590,z:key(t,[[18.95,.96],[19.3,1.06],[21.5,1.12]])};street(cam,1);const m=talk(t,['m2']);let oi;
  inC(cam,()=>{fig('st',{t,x:655,y:GY,bd:1,hd:1,brow:1,smile:-1,px:1,red:.2,lean:.06,aR:[85,-300],aL:[-95,-300],vein:1,lab:.88});fig('ka',{t,x:1265,y:GY,bd:-1,hd:-1,brow:1,smile:-1,px:-1,lean:-.06,aR:[95,-300],aL:[-85,-300],lab:.84});
   oi={t,x:960+sin(t*50)*3,y:GY+50,s:.74,sq:1,bd:1,hd:sin(t*4.2)>0?.6:-.6,m,brow:-1,bup:.6,eye:1.3,pr:9,sweat:1,shrug:1,smile:-1,aL:[-170,-450],aR:[170,-450],noblink:1};fig('ich',oi)});
  bubble(t<20.2?['Uh… ladies?']:['I can','EXPLAIN!'],540,300,...(p=>[p[0],p[1]+30])(top(cam,oi,0,60)),t<20.2?shown(t,'m2'):Math.min(A(t,20.2),shown(t,'m2')),{fs:78});
 }else if(t<24.85){
  const go=cl(t-23.55,0,2),cam={x:960,y:590,z:1.0};street(cam);const w=go>0?1:0;let a,b;const dx=go*go*330+go*250;
  inC(cam,()=>{const L=key(t,[[21.6,0],[21.95,1]]);const slide=key(t,[[22.9,0],[23.5,1]]);
   fig('ich',{t,x:960-slide*300,y:GY-20,s:.9,bd:1,hd:key(t,[[21.6,-.6],[22.2,-.6],[22.7,.8]]),brow:-1,eye:1.2,pr:10,smile:-1,m:t>23.5?.45:0,mw:.7,sweat:.6,shrug:.4});
   a={t,x:635+slide*330+dx,y:GY+12,bd:1,hd:1,m:talk(t,['g4']),brow:-.2,smile:1,px:.8,bup:L*.5,walk:Math.max(w,(slide>0&&slide<1)?1:0),ph:t*9,aR:[125,-400],prop:'papers',aL:[-110,-280],lab:.88};
   b={t,x:1295+dx,y:GY+20,bd:w?1:-1,hd:w?.6:-1,m:talk(t,['k3']),smile:1,bup:L*.6,walk:w,ph:t*9+1,wig:t>22.8&&t<23.5?.6:0,aL:w?[-150,-400]:[-125,-430],aR:w?[150,-420]:[120,-300],prop:w?'phone':0,lab:.84};
   fig('ka',b);fig('st',a)});
  bubble(['Coffee?'],430,350,...top(cam,a,60,155),shown(t,'g4',.35),{fs:92});bubble(['Absolutely!'],700,350,...top(cam,b,0,175),shown(t,'k3',.35),{fs:92});
 }else if(t<28.2){
  const cam={x:960,y:key(t,[[24.85,570],[27.8,610]]),z:key(t,[[24.85,1.0],[27.8,1.33]])};street(cam);c.fillStyle='rgba(60,70,140,.38)';c.fillRect(0,0,W,H);
  const m=talk(t,['m3']);const o={t,x:960,y:GY-10,bd:1,hd:.5,hy:26,tilt:.1,sq:.5,m,brow:-1,lid:.35,py:.5,smile:-1.2,aL:[-105,-235],aR:[105,-235]};
  inC(cam,()=>{fig('ich',o);const u=(t-24.9)/2.6;c.save();c.translate(420+u*1100,960-Math.abs(sin(u*9))*110);c.rotate(t*6);P(c,'#c9762f',6,g=>{g.moveTo(-34,0);g.quadraticCurveTo(0,-32,34,0);g.quadraticCurveTo(0,32,-34,0);g.moveTo(-46,0);g.lineTo(20,0)});c.restore()});
  bubble(['Oh great.',"Now I'm",'all alone.'],540,280,...(p=>[p[0],p[1]+20])(top(cam,o,30,130)),shown(t,'m3'),{fs:76});
 }else{
  const T=Math.min(t,31.75);const cam={x:955,y:590,z:key(t,[[28.2,1.0],[30.5,1.02],[30.8,.96],[31.75,.96],[31.85,1.0],[END,1.03]])};street(cam);
  const wh=T>29.08,hd=key(T,[[29.05,-.7],[29.25,1]],back),sh=key(T,[[30.5,0],[30.8,1]]),mx=key(T,[[28.2,1750],[29.9,1268]])+sh*62,walking=T<29.9?1:0,pop=back(A(T,30.62,.25));
  inC(cam,()=>{
   if(T>30.55){const o1={t:T,m:Math.max(talk(T,['gk']),.35),mw:.85,eye:1.3,pr:11,px:1,brow:1,noblink:1};
    fig('ka',{...o1,x:lerp(100,500,pop),y:GY-30,s:.86,bd:1,hd:1,aR:[110,-300],aL:[-120,-560],m:Math.max(talk(T,['gk2']),.35),lab:.7});fig('st',{...o1,x:lerp(150,716,pop),y:GY+5,s:.94,bd:1,hd:1,red:.3,aR:[135,-540],prop:'cup',lab:.84})}
   fig('ich',{t:T,x:key(T,[[28.2,828],[30.5,828],[30.8,962]]),y:GY,bd:-1,hd,hx:wh?18:0,hy:wh?6:22,tilt:wh?.13:-.08,lean:wh?.1:0,m:talk(T,['m4']),smile:wh?1:-1.2,eye:wh?1.2:1,lid:wh?0:.35,px:wh?1:-.4,heart:T>29.35,brow:wh?0:-1,bup:wh?.8:0,blush:wh?1:0,aL:[-120,-270],aR:[115,-270],noblink:wh});
   fig('mi',{t:T,x:mx,y:GY+45,s:1.02,bd:-1,hd:-.75,lid:.55,smile:1,walk:walking,ph:T*6,aL:[-125,-270],prop:'pillow',aR:[120,-280]});
   for(let i=0;i<3;i++){const u=(T*.6+i/3)%1;c.save();c.globalAlpha=1-u;c.translate(mx+60+u*70,220-u*170);c.rotate(.2);c.font=(50+u*60)+'px Anton';c.lineJoin='round';c.lineWidth=14;c.strokeStyle=INK;c.strokeText('Z',0,0);c.fillStyle='#fff';c.fillText('Z',0,0);c.restore()}
  });
  bubble(['Oh, hello there!'],480,350,500,560,shown(T,'m4',.15),{fs:92});
  if(T>30.7&&t<32.7)bubble(['SERIOUSLY, BRO?!'],500,360,310,625,A(T,30.75),{fs:70,spiky:1});
  if(t>31.75){const f=1-A(t,31.75,.25);c.fillStyle=`rgba(255,255,255,${f*.9})`;c.fillRect(0,0,W,H);const b=back(A(t,31.75,.25))*26;c.strokeStyle='#fff';c.lineWidth=b*2;c.strokeRect(0,0,W,H);c.strokeStyle=INK;c.lineWidth=8;c.strokeRect(b,b,W-2*b,H-2*b);
   sfx('WHICH MEME',540,250,-.04,A(t,32.75,.25),170,'#fff');sfx('IS THIS?',540,440,-.04,A(t,32.9,.25),170,'#ffd23f');sfx('TELL ME IN THE',540,1500,-.03,A(t,34.35,.25),112,'#fff');sfx('COMMENTS!',540,1630+sin(t*9)*6,-.03,A(t,34.45,.25),150,'#ffd23f')}
 }
 for(const s of [2.85,5.35,10.32,13.85,18.95])if(t>=s&&t<s+.1){c.fillStyle=`rgba(255,255,255,${.75*(1-(t-s)/.1)})`;c.fillRect(0,0,W,H)}
}

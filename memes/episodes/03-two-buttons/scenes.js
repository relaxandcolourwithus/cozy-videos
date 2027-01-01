// Folge 03: Neujahrsmorgen, rote Knoepfe, redendes Sofa, Fitnessstudio
ST.gus={m:1,skin:'#efb48a',top:'#2b8fb8',top2:'#1f6f92',leg:'#f2e3c6',shoe:'#ff8fb0',R:138,lab:[''],
 torso(){poly(c,[[-44,-508],[0,-372],[44,-508]],'#fff',6);for(const i of[-1,1])P(c,'#8fd6ef',6,g=>{g.moveTo(i*62,-514);g.lineTo(i*34,-510);g.lineTo(-i*2,-372);g.lineTo(i*26,-356);g.closePath()});
  P(c,'#8fd6ef',6,g=>{g.moveTo(-98,-350);g.quadraticCurveTo(0,-326,98,-350);g.lineTo(100,-318);g.quadraticCurveTo(0,-294,-100,-318);g.closePath()});P(c,'#8fd6ef',6,g=>{g.moveTo(-8,-330);g.lineTo(-26,-262);g.lineTo(2,-262);g.lineTo(14,-330);g.closePath()})},
 front(R,hd,fx){P(c,'#6b3a22',8,g=>{const q=[[-1.05,.05],[-1.16,-.4],[-1.02,-.7],[-.96,-1.02],[-.5,-1.12],[0,-1.2],[.5,-1.12],[.96,-1.02],[1.02,-.7],[1.16,-.4],[1.05,.05],[.9,-.42],[.6,-.66],[.1,-.74],[-.4,-.7],[-.88,-.42]];q.forEach((p,i)=>i?g.lineTo(p[0]*R,p[1]*R):g.moveTo(p[0]*R,p[1]*R));g.closePath()});
  const x=fx+hd*4,y=50;P(c,'#6b3a22',6,g=>{g.moveTo(x-58,y+8);g.quadraticCurveTo(x-40,y-22,x,y-8);g.quadraticCurveTo(x+40,y-22,x+58,y+8);g.quadraticCurveTo(x+24,y+10,x,y+6);g.quadraticCurveTo(x-24,y+10,x-58,y+8)});
  // Partyhut
  c.save();c.translate(-28,-R*1.06);c.rotate(-.24);poly(c,[[-62,8],[0,-128],[62,8]],'#ff4f8b',8);c.save();c.beginPath();c.moveTo(-62,8);c.lineTo(0,-128);c.lineTo(62,8);c.clip();c.fillStyle='#ffd23f';for(const y of[-22,-72])c.fillRect(-80,y,160,20);c.restore();poly(c,[[-62,8],[0,-128],[62,8]],null,8);ell(c,0,-130,21,21,'#7fe3ff',7);c.restore()}};
ST.bree={skin:'#8a5636',top:'#ff3f81',top2:'#8a5636',leg:'#4b3fa8',shoe:'#c8ff3f',R:132,lab:[''],
 back(R,hd){c.save();c.translate(-hd*R*.2,-R*1.1);P(c,'#ffb02e',8,g=>{g.moveTo(0,10);g.bezierCurveTo(-hd*80,-150,-hd*290,-90,-hd*240,130);g.bezierCurveTo(-hd*200,60,-hd*150,20,-hd*60,40);g.closePath()});ell(c,-hd*8,0,30,26,'#22d3c5',7);c.restore();ell(c,0,-10,R*1.08,R*1.06,'#ffb02e',8)},
 front(R,hd,fx){P(c,'#ffb02e',8,g=>{g.moveTo(-R*1.05,-R*.05);g.bezierCurveTo(-R*1.1,-R*1.4,R*1.1,-R*1.4,R*1.05,-R*.05);g.quadraticCurveTo(R*.85,-R*.62,0,-R*.74);g.quadraticCurveTo(-R*.85,-R*.62,-R*1.05,-R*.05)});
  P(c,'#22d3c5',7,g=>{g.moveTo(-R*1.02,-R*.4);g.quadraticCurveTo(fx*.4,-R*.96,R*1.02,-R*.4);g.lineTo(R*.95,-R*.7);g.quadraticCurveTo(fx*.4,-R*1.26,-R*.95,-R*.7);g.closePath()})},
 torso(){c.fillStyle='#fff';c.save();c.beginPath();c.rect(-96,-420,192,30);c.clip();c.fillRect(-94,-414,188,18);c.restore();P(c,null,5,g=>{g.moveTo(-40,-512);g.quadraticCurveTo(-20,-430,0,-424);g.quadraticCurveTo(20,-430,40,-512)});ell(c,0,-412,22,18,'#ffd23f',6);ell(c,2,-412,6,6,INK,0)}};
const armTop=(n,side,h,col)=>{const a=[side*82,-478],m=[(a[0]+h[0])/2+side*46,(a[1]+h[1])/2+46];limb(c,a,m,h,42,col);ell(c,h[0],h[1],27,25,ST[n].skin,7)};
const point=(n,side,h,col)=>{armTop(n,side,h,col);limb(c,[h[0],h[1]+14],[h[0]+2,h[1]+34],[h[0]+2,h[1]+56],19,ST[n].skin);c.fillStyle=ST[n].skin;c.beginPath();c.ellipse(h[0],h[1]+4,21,18,0,0,7);c.fill()};
const towel=()=>{c.save();c.rotate(.15);P(c,'#fff',8,g=>{g.moveTo(-74,-34);g.quadraticCurveTo(-10,-54,58,-34);g.quadraticCurveTo(74,0,66,46);g.quadraticCurveTo(74,90,58,118);g.lineTo(14,112);g.quadraticCurveTo(24,60,8,30);g.quadraticCurveTo(-40,34,-76,20);g.closePath()});c.lineWidth=7;c.strokeStyle='#ff8fb0';c.beginPath();c.moveTo(18,92);c.lineTo(58,98);c.stroke();c.restore()};
/* Pult: Oberkante Mitte = 0,0 ; Breite etwa 1060 */
const BX=[-245,225];
function desk(t,la,lb,o={}){const pa=o.a||0,pb=o.b||0;
 poly(c,[[-470,0],[470,0],[545,420],[-545,420]],'#8e97b8',10);poly(c,[[-470,0],[470,0],[476,30],[-476,30]],'#c3cae2',7);
 poly(c,[[-545,420],[545,420],[530,1100],[-530,1100]],'#5d658a',10);
 c.save();c.beginPath();c.rect(-540,436,1080,74);c.clip();c.fillStyle='#ffd23f';c.fillRect(-540,436,1080,74);c.fillStyle=INK;for(let i=-10;i<12;i++){c.beginPath();c.moveTo(i*80,510);c.lineTo(i*80+40,510);c.lineTo(i*80+90,436);c.lineTo(i*80+50,436);c.fill()}c.restore();P(c,null,8,g=>g.rect(-540,436,1080,74));
 c.save();c.translate(0,640);c.rotate(-.03);poly(c,[[-300,-62],[300,-62],[300,62],[-300,62]],'#fff',8);c.fillStyle='#d4213a';c.font='66px Anton';c.textAlign='center';c.textBaseline='middle';c.fillText('NEVER PRESS BOTH!',0,2);c.restore();
 for(const[x,y]of[[-440,40],[440,40],[-505,385],[505,385]])ell(c,x,y+12,11,11,'#dfe4f5',5);
 [[BX[0],pa,la],[BX[1],pb,lb]].forEach(([x,p,l])=>{ell(c,x,128,168,66,'#3a4064',9);ell(c,x,116,150,56,'#dfe4f5',7);
  const h=82*(1-p*.72);P(c,'#a80f22',8,g=>{g.ellipse(x,106,124,44,0,0,PI);g.lineTo(x-124,106-h*.5);g.ellipse(x,106-h*.5,124,44,0,PI,0);g.closePath()});
  P(c,p>.5?'#ff6a5a':'#f0283c',8,g=>g.ellipse(x,106-h*.5,124,62*(1-p*.25),0,0,7));c.fillStyle='rgba(255,255,255,.6)';c.beginPath();c.ellipse(x-44,84-h*.5,36,13,-.35,0,7);c.fill();
  P(c,'#fffbe9',8,g=>g.roundRect(x-205,212,410,184,18));c.fillStyle=INK;c.textAlign='center';c.textBaseline='middle';let f=70;c.font=f+'px Anton';while(Math.max(...l.map(s=>c.measureText(s).width))>350)c.font=(--f)+'px Anton';l.forEach((s,i)=>c.fillText(s,x,303+(i-(l.length-1)/2)*f*1.16))})}
const GL=['START','TODAY'],GM=['START','MONDAY'],CQ=['QUIT','MY JOB'],CJ=['JOIN','THEM'];
/* Sofa: Fusspunkt Mitte 0,0 ; eigene Figur */
function sofa(t,o={}){const m=o.m||0,run=o.run,ph=t*20;
 for(const[i,x]of[[1,-205],[-1,-70],[1,75],[-1,205]]){const s=run?sin(ph+(x>0?1.4:0))*i:0,l=run?Math.max(0,Math.cos(ph+(x>0?1.4:0))*i)*40:0;limb(c,[x,-120],[x+s*24,-70],[x+s*58,-26-l],30,'#b87333');P(c,run?'#c8ff3f':'#7a4a22',7,g=>{g.ellipse(x+s*58+(run?12:0),-12-l,run?46:26,run?25:16,0,PI,2*PI);g.lineTo(x+s*58+(run?58:26),-2-l);g.lineTo(x+s*58-(run?34:26),-2-l);g.closePath()})}
 P(c,'#8a4fd0',10,g=>{g.moveTo(-290,-130);g.lineTo(-290,-430);g.quadraticCurveTo(-285,-560,-150,-556);g.quadraticCurveTo(0,-590,150,-556);g.quadraticCurveTo(285,-560,290,-430);g.lineTo(290,-130);g.closePath()});
 c.fillStyle='rgba(255,255,255,.13)';c.beginPath();c.ellipse(-140,-500,110,26,-.08,0,7);c.fill();
 P(c,'#a06be6',9,g=>g.roundRect(-250,-250,500,80,34));P(c,'#7540b8',9,g=>g.roundRect(-262,-178,524,92,26));
 for(const i of[-1,1])P(c,'#9a62de',10,g=>{g.moveTo(i*240,-90);g.lineTo(i*240,-280);g.bezierCurveTo(i*220,-370,i*370,-370,i*352,-280);g.lineTo(i*342,-90);g.closePath()}),ell(c,i*297,-302,25,25,'#7540b8',6);
 const eo=o.eye??1;if(!o.noface){for(const i of[-1,1]){const x=i*82,y=-430;ell(c,x,y,52,54*eo,'#fff',8);c.save();c.beginPath();c.ellipse(x,y,49,51*eo,0,0,7);c.clip();c.fillStyle=INK;c.beginPath();c.arc(x+(o.px||0)*20,y+(o.py||0)*18,o.pr||22,0,7);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(x+(o.px||0)*20+7,y+(o.py||0)*18-8,7,0,7);c.fill();if(o.lid){c.fillStyle='#7540b8';c.fillRect(x-60,y-70,120,18+104*o.lid)}c.restore();if(o.lid)P(c,null,8,g=>{const yy=y-52+104*o.lid;g.moveTo(x-50,yy);g.lineTo(x+50,yy)});
   P(c,null,15,g=>{g.moveTo(x-40,y-78+(o.brow||0)*i*16-(i>0?(o.up||0)*26:0));g.quadraticCurveTo(x,y-96-(i>0?(o.up||0)*30:0),x+40,y-78-(o.brow||0)*i*16-(i>0?(o.up||0)*26:0))})}
  const my=-322;if(m>.08){c.save();c.beginPath();c.ellipse(0,my,46+m*26,12+m*36,0,0,7);c.fillStyle='#5a1236';c.fill();c.clip();c.fillStyle='#ff7c8c';c.beginPath();c.ellipse(0,my+32*m+8,42,24*m+4,0,0,7);c.fill();c.restore();ell(c,0,my,46+m*26,12+m*36,null,8)}else P(c,null,10,g=>{g.moveTo(-58,my-10);g.quadraticCurveTo(10,my+34,66,my-20)})}
 if(o.sweat)for(let i=0;i<6;i++){const u=(t*1.4+i/6)%1,a=i%2?1:-1;c.save();c.globalAlpha=1-u;P(c,'#7fd6ff',6,g=>{const x=a*(300+u*120),y=-500-sin(u*PI)*80+u*90+i*16;g.moveTo(x,y-28);g.quadraticCurveTo(x+21,y+10,x,y+17);g.quadraticCurveTo(x-21,y+10,x,y-28)});c.restore()}}
/* Wohnzimmer nach der Silvesterparty */
const RW=3000,RO=800,mk=f=>{const q=createCanvas(RW,3000),g=q.getContext('2d');g.translate(0,RO);f(g);return q};
const floor=(g,a,b)=>{g.fillStyle=a;g.fillRect(0,864,RW,1400);g.lineWidth=5;g.strokeStyle=b;for(let r=0;r<9;r++){const y=864+r*34+r*r*13;g.beginPath();g.moveTo(0,y);g.lineTo(RW,y);g.stroke()}g.strokeStyle=INK;g.lineWidth=7;g.beginPath();g.moveTo(0,864);g.lineTo(RW,864);g.stroke()};
const home=mk(g=>{g.fillStyle='#ffc46b';g.fillRect(0,-RO,RW,1700);g.fillStyle='#ffb04f';for(let y=-RO;y<860;y+=90)for(let x=(y/90%2?45:0);x<RW+50;x+=90){g.beginPath();g.moveTo(x,y-26);g.lineTo(x+20,y);g.lineTo(x,y+26);g.lineTo(x-20,y);g.fill()}
 poly(g,[[-10,806],[RW+10,806],[RW+10,864],[-10,864]],'#fff',7);floor(g,'#b5654a','rgba(27,20,48,.28)');
 ell(g,1100,1090,620,120,'#4fb7a5',8);ell(g,1100,1090,520,94,'#7fd6c5',6);
 for(const x of[560,1420,2200]){poly(g,[[x,20],[x+330,20],[x+330,460],[x,460]],'#fff',8);poly(g,[[x+22,42],[x+308,42],[x+308,438],[x+22,438]],'#9fd8ff',6);g.save();g.beginPath();g.rect(x+22,42,286,396);g.clip();ell(g,x+70,440,150,80,'#fff',6);ell(g,x+250,450,150,70,'#fff',6);g.fillStyle='#fff';for(let i=0;i<22;i++){g.beginPath();g.arc(x+30+rnd(i+x)*270,55+rnd(i*3+x)*330,6,0,7);g.fill()}g.restore();poly(g,[[x+156,42],[x+174,42],[x+174,438],[x+156,438]],'#fff',5);poly(g,[[x-20,460],[x+350,460],[x+350,490],[x-20,490]],'#fff',7)}
 const col=['#ff4f8b','#22d3c5','#8a4fd0','#f0283c','#3f7be8'];for(let k=0;k<4;k++){g.beginPath();g.moveTo(k*750,-150);g.quadraticCurveTo(k*750+375,70,k*750+750,-150);g.lineWidth=8;g.strokeStyle=INK;g.stroke();for(let i=0;i<8;i++){const u=(i+.5)/8,x=k*750+u*750,y=-150+220*2*u*(1-u);poly(g,[[x-34,y],[x+34,y],[x,y+74]],col[(i+k)%5],6)}}
 const bal=(x,y,cc)=>{g.beginPath();g.moveTo(x,y+80);g.quadraticCurveTo(x+30,y+200,x-10,y+330);g.lineWidth=5;g.strokeStyle=INK;g.stroke();poly(g,[[x-14,y+98],[x+14,y+98],[x,y+78]],cc,6);ell(g,x,y,68,84,cc,8);g.fillStyle='rgba(255,255,255,.5)';g.beginPath();g.ellipse(x-24,y-32,13,22,.4,0,7);g.fill()};bal(1290,330,'#ff4f8b');bal(1210,420,'#22d3c5');bal(1980,350,'#8a4fd0');bal(480,370,'#3f7be8');
 for(let i=0;i<130;i++){g.save();g.translate(rnd(i)*RW,890+rnd(i+200)*420);g.rotate(rnd(i+50)*6);g.fillStyle=col[i%5];g.fillRect(-13,-6,26,12);g.restore()}});
const gym=mk(g=>{g.fillStyle='#35406e';g.fillRect(0,-RO,RW,1700);g.fillStyle='#3e4a7e';for(let x=0;x<RW;x+=200)g.fillRect(x,-RO,100,1700);poly(g,[[-10,-60],[RW+10,-60],[RW+10,-10],[-10,-10]],'#c8ff3f',7);
 for(let x=60;x<RW;x+=620){poly(g,[[x,60],[x+540,60],[x+540,560],[x,560]],'#a9dcf2',9);g.fillStyle='rgba(255,255,255,.45)';g.beginPath();g.moveTo(x+60,555);g.lineTo(x+250,65);g.lineTo(x+340,65);g.lineTo(x+150,555);g.fill()}
 for(let x=90;x<RW;x+=620){poly(g,[[x,640],[x+480,640],[x+480,664],[x,664]],'#7d86ad',7);poly(g,[[x,770],[x+480,770],[x+480,794],[x,794]],'#7d86ad',7);for(const[y,cc]of[[612,'#ff3f81'],[742,'#22d3c5']])for(let i=0;i<4;i++){const q=x+66+i*116;g.fillStyle=INK;g.fillRect(q-26,y-7,52,14);for(const s of[-1,1])P(g,cc,6,z=>z.roundRect(q+s*32-15,y-28,30,56,8))}}
 floor(g,'#5a6087','rgba(27,20,48,.35)')});
function place(img,base,cam,f){c.fillStyle=base;c.fillRect(0,0,W,H);inC(cam,()=>{const w=W/cam.z+40,h=H/cam.z+40,x=cl(cam.x-w/2,0,RW-w),y=Math.max(-RO,cam.y-h/2);c.drawImage(img,x,y+RO,w,h,x,y,w,h);f()})}
/* Laufband von der Seite, Sofa mit Gus */
function mill(t,f){const Y=1110;poly(c,[[610,Y-40],[1480,Y-40],[1500,Y+34],[590,Y+34]],'#2b2f4d',9);c.save();c.beginPath();c.rect(620,Y-34,850,30);c.clip();c.fillStyle='#6a7199';c.fillRect(600,Y-40,900,40);c.fillStyle='#c8ff3f';for(let i=0;i<10;i++){const x=600+(((i*100-t*900)%1000)+1000)%1000;c.fillRect(x,Y-40,34,40)}c.restore();P(c,null,7,g=>g.rect(616,Y-38,858,34));
 limb(c,[1440,Y-20],[1455,Y-250],[1440,Y-430],28,'#aeb6d6');f(Y-34);
 c.save();c.translate(1424,Y-470);c.rotate(-.12);P(c,'#2b2f4d',8,g=>g.roundRect(-80,-58,160,116,18));c.fillStyle=(t*3%1)<.6?'#c8ff3f':'#86b01f';c.font='50px Anton';c.textAlign='center';c.textBaseline='middle';c.fillText('MAX',0,2);c.restore()}
const snack=()=>at(0,-118,.62,popcorn);
const split=(t,id,s2,a,b,...r)=>bubble(t<s2?a:b,...r.slice(0,4),t<s2?shown(t,id):Math.min(A(t,s2),shown(t,id)),r[4]);
const hov=(t,a,b)=>lerp(a,b,.5+.5*Math.max(-1,Math.min(1,sin(t*3.1-1.4)*1.6)));
function frame(t){c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;
 const DX=1100,DY=700,DS=.76;
 if(t<3.6){ // Die Situation
  const cam={x:DX,y:602,z:key(t,[[0,1.3],[3.6,1.4]],x=>x)};let o;const h=[hov(t,-178,162),-438+sin(t*34)*4];
  place(home,'#ffc46b',cam,()=>{at(560,1010,.92,()=>sofa(t,{lid:.5,px:1,up:0}));
   o={t,x:DX,y:GY,bd:1,hd:cl(-sin(t*3.1-1.4)*-1.2,-.7,.7),m:talk(t,['g1']),brow:-1,bup:.5,eye:1.2,pr:11,px:cl(sin(t*3.1-1.4)*1.4,-.9,.9),py:1,sweat:1,aR:[104+sin(t*9)*12,-772],pR:towel,aL:h,tilt:sin(t*26)*.012,noblink:1};fig('gus',o);
   at(DX,DY,DS,()=>desk(t,GL,GM));c.save();c.translate(DX,GY);point('gus',-1,h,ST.gus.top2);c.restore()});
  split(t+.3,'g1',1.55,['New year, NEW ME!'],['Start TODAY …','or start MONDAY?'],540,250,...(p=>[p[0]-40,p[1]+18])(top(cam,o,-60,150)),{fs:76});
 }else if(t<5.6){ // Nahaufnahme, Schweiss
  burst('#3f7be8','#5f97ff',t,.5);const cam={x:0,y:-625,z:key(t,[[3.6,1.75],[5.6,2.1]])},m=talk(t,['g2']),j=sin(t*55)*4;
  const o={t,x:j,y:0,bd:1,hd:.15,m:Math.max(m,.1),brow:-1.2,bup:.4,eye:1.3,pr:8,px:sin(t*10)*.8,py:.2,sweat:1,aR:[108+sin(t*12)*14,-775],pR:towel,aL:[-120,-440],noblink:1};inC(cam,()=>fig('gus',o));
  for(let i=0;i<14;i++){const u=(t*.9+rnd(i))%1;const x=60+rnd(i+30)*960;if(Math.abs(x-540)<330)continue;P(c,'#aee6ff',7,g=>{const y=u*2100-80;g.moveTo(x,y-44);g.quadraticCurveTo(x+34,y+16,x,y+28);g.quadraticCurveTo(x-34,y+16,x,y-44)})}
  sfx('WHY IS THIS',540,1470,-.04,A(t,3.85),150,'#fff');sfx('SO HARD?!',540,1640,-.04,A(t,4.3),170,'#ffd23f');
 }else if(t<8.1){ // Trainerin
  burst('#22c5b8','#4fdccf',t);const e=back(A(t,5.6,.3)),cam={x:0,y:-600,z:key(t,[[5.6,1.4],[8,1.6]])},m=talk(t,['c1']);
  const o={t,x:lerp(600,-30,e),y:0,bd:1,hd:.6,m,brow:.5,eye:1.05,px:.6,aR:[195,-560+sin(t*15)*22*m],aL:[-170,-330],tilt:sin(t*8)*.05*m,lean:.03};inC(cam,()=>fig('bree',o));
  split(t,'c1',7.0,['DUDE, just press ONE!'],["It's not that deep!"],540,290,...top(cam,o,30,180),{fs:72});
 }else if(t<11.3){ // Sofa fluestert
  const cam={x:560,y:620,z:key(t,[[8.1,1.15],[11.2,1.42]])},m=talk(t,['s1']);
  place(home,'#ffc46b',cam,()=>at(560,1030,1,()=>{c.scale(1+.02*sin(t*5),1-.02*sin(t*5));sofa(t,{m,lid:t>9.9&&t<10.1?1:.42,px:.5,up:1})}));
  const g=c.createRadialGradient(540,960,260,540,960,1150);g.addColorStop(0,'rgba(255,60,140,.05)');g.addColorStop(1,'rgba(70,0,90,.82)');c.fillStyle=g;c.fillRect(0,0,W,H);
  for(let i=0;i<7;i++){const u=(t*.32+i/7)%1,x=90+rnd(i+4)*900,y=1750-u*1500,r=26+rnd(i)*22;c.save();c.globalAlpha=Math.min(1,(1-u)*2)*.9;P(c,'#ff4f8b',7,q=>{q.moveTo(x,y+r);q.bezierCurveTo(x-r*1.7,y-r*.1,x-r*.8,y-r*1.2,x,y-r*.35);q.bezierCurveTo(x+r*.8,y-r*1.2,x+r*1.7,y-r*.1,x,y+r)});c.restore()}
  const s2=9.35,dn=pr(cam,560,455);split(t,'s1',s2,['Hey there …'],['Sit down.',"You've EARNED it."],540,330,...dn,{fs:84});
 }else if(t<15.1){ // Zwischen Sofa und Trainerin
  const cam={x:900,y:590,z:1.0},c2=t>13.35;let a,b;
  place(home,'#ffc46b',cam,()=>{at(620,1025,.92,()=>sofa(t,{lid:.4,px:1,up:1}));const e=back(A(t,13.3,.25));
   b={t,x:lerp(1950,1290,e),y:GY+30,bd:-1,hd:-.8,m:talk(t,['c2']),brow:1,eye:1.1,px:-.9,vein:1,lean:-.05,aL:[-150,-540+sin(t*18)*16],aR:[150,-320],noblink:1};
   a={t,x:key(t,[[11.3,1000],[13.2,950],[13.5,925]]),y:GY+10,bd:-1,hd:key(t,[[13.35,-.8],[13.55,.7]],back),m:talk(t,['g3']),heart:t<13.35,eye:1.15,px:c2?.9:-.7,pr:c2?9:17,brow:c2?-1:0,bup:.6,blush:c2?0:1,smile:c2?-1:1,lean:c2?.04:-.08,aL:[-165,-400],aR:[120,-290],noblink:1};fig('gus',a);fig('bree',b)});
  if(!c2)split(t,'g3',12.1,['Okay …'],['The couch makes','a GOOD POINT.'],540,210,...(p=>[p[0]+30,p[1]+30])(top(cam,a,20,150)),{fs:80});
  else bubble(['Do NOT listen','to the COUCH!'],560,230,...top(cam,b,0,170),shown(t,'c2',.3),{fs:84,spiky:1});
 }else if(t<18.0){ // BEIDE!
  const hit=t>=17,sh=hit?(1-A(t,17,.7))*26:0,cam={x:DX+sin(t*90)*sh,y:602+Math.cos(t*80)*sh,z:key(t,[[15.1,1.25],[16.9,1.42],[17.05,1.3]])};let o;
  const u=hit?1:key(t,[[16.82,0],[17,1]],x=>x*x),rise=key(t,[[16.0,0],[16.35,1]],back),w=sin(t*40)*6*(hit?0:rise);
  const L=[lerp(lerp(-150,-205,rise),-186,u)+w,lerp(lerp(-400,-800,rise),-262,u)],R=[lerp(lerp(150,205,rise),171,u)-w,lerp(lerp(-400,-800,rise),-262,u)];
  place(home,'#ffc46b',cam,()=>{at(560,1010,.92,()=>sofa(t,{eye:1.1,px:1,pr:13}));
   o={t,x:DX,y:GY,bd:1,hd:0,m:hit?.9:talk(t,['g4']),brow:t>15.9?1.1:0,eye:1.2,pr:9,px:0,py:hit?.5:0,red:t>16?.5:0,vein:t>16,aL:L,aR:R,noblink:1};fig('gus',o);
   const p=hit?1:0;at(DX,DY,DS,()=>desk(t,GL,GM,{a:p,b:p}));
   if(u>.25||rise<.1){c.save();c.translate(DX,GY);armTop('gus',-1,L,ST.gus.top2);armTop('gus',1,R,ST.gus.top);c.restore()}
   if(hit)for(const bx of BX){const k=A(t,17,.5);if(k<1)for(let i=0;i<9;i++){const q=-PI*(i+.5)/9,r=130+150*k;at(DX+bx*DS+Math.cos(q)*r,770+sin(q)*r*.9,1-k,()=>P(c,'#ffd23f',7,g=>{for(let z=0;z<10;z++){const rr=z%2?16:38,an=z*PI/5;z?g.lineTo(Math.cos(an)*rr,sin(an)*rr):g.moveTo(rr,0)}g.closePath()}))}}});
  if(!hit)split(t,'g4',16.0,['You know what?'],['I choose BOTH!'],540,210,...(p=>[p[0]+20,p[1]+70])(top(cam,o,40,150)),{fs:88});
  else sfx('SMAAASH!',540,270,-.07,A(t,17,.15),230,'#ff4b3e');
 }else if(t<21.7){ // Maschine rechnet
  const fl=.5+.5*sin(t*11);burst(fl>.5?'#d4213a':'#a8152b','#ef4257',t,.9);const m=talk(t,['m1']),ok=t>20.0,cc=ok?'#8dff6a':'#ff5a5a';
  c.save();c.translate(540+sin(t*50)*3,980);
  for(const i of[-1,1])limb(c,[i*200,300],[i*210,500],[i*200,1200],60,'#7d86ad');
  for(const i of[-1,1]){P(c,'#ffb02e',9,g=>{g.moveTo(i*300-60,-330);g.lineTo(i*300-60,-390);g.arc(i*300,-390,60,PI,0);g.lineTo(i*300+60,-330);g.closePath()});c.save();c.globalAlpha=.45*fl;c.fillStyle='#fff3b0';c.beginPath();c.arc(i*300,-390,100,0,7);c.fill();c.restore()}
  P(c,'#8e97b8',11,g=>g.roundRect(-470,-340,940,700,60));P(c,'#10182e',10,g=>g.roundRect(-400,-275,800,500,36));c.fillStyle='rgba(255,255,255,.05)';for(let y=-270;y<220;y+=16)c.fillRect(-396,y,792,7);
  c.strokeStyle=cc;c.fillStyle=cc;c.lineCap='round';c.lineWidth=20;for(const i of[-1,1]){c.beginPath();if(ok){c.arc(i*130,-110,52,PI,0)}else{c.moveTo(i*130-44,-164);c.lineTo(i*130+44,-76);c.moveTo(i*130+44,-164);c.lineTo(i*130-44,-76)}c.stroke()}
  c.beginPath();for(let i=0;i<=30;i++){const x=-130+i*260/30,y=0+(m>.05?sin(i*1.1+t*30)*46*m:(ok?sin(i/30*PI)*34:-sin(i/30*PI)*24));i?c.lineTo(x,y):c.moveTo(x,y)}c.stroke();
  c.font='76px Anton';c.textAlign='center';c.textBaseline='middle';
  if(ok){const p=cl((t-20)/1.5);c.lineWidth=8;c.strokeRect(-300,110,600,64);c.fillRect(-288,122,576*p,40)}else if((t*3)%1<.75)c.fillText('ERROR 404',0,140);
  for(let i=0;i<4;i++)ell(c,-330+i*80,290,24,24,['#ffd23f','#22d3c5','#ff3f81','#c8ff3f'][(i+Math.floor(t*8))%4],7);
  c.restore();
  capbox(t<20?['WILLPOWER','NOT FOUND!']:['Creating a','COMPROMISE …'],540,300,t<20?A(t,18.85):Math.min(1,A(t,20)),104);
 }else if(t<25.6){ // Der Kompromiss
  const cam={x:1050,y:790+Math.abs(sin(t*20))*5,z:key(t,[[21.7,1.25],[22.2,1.0],[25.5,1.02]])},bo=-Math.abs(sin(t*20))*16,s2=t>23.95;let o;
  place(gym,'#35406e',cam,()=>{mill(t,Y=>{c.save();c.translate(1020,Y+bo);sofa(t,{run:1,m:Math.max(talk(t,['s2']),.25),eye:1.2,pr:10,px:0,brow:-1,sweat:1,noface:0});c.restore();
    o={t,x:1020,y:Y+bo-180,sit:1,s:.86,bd:1,hd:.3,m:talk(t,['g5'])};});
   // Gus liegt oben auf der Lehne
   c.save();c.translate(1000,1076+bo-555);c.rotate(0);limb(c,[130,-60],[240,-90],[330,-20],50,ST.gus.leg);limb(c,[120,-40],[220,-20],[300,22],50,ST.gus.leg);for(const[x,y]of[[345,-26],[316,22]])P(c,'#ff8fb0',7,g=>g.ellipse(x,y-10,26,44,.2,0,7));
   P(c,ST.gus.top,9,g=>{g.moveTo(-130,-110);g.quadraticCurveTo(20,-140,160,-88);g.lineTo(160,-10);g.quadraticCurveTo(0,20,-130,-6);g.closePath()});poly(c,[[60,-122],[96,-114],[92,2],[56,6]],'#8fd6ef',6);
   limb(c,[-70,-70],[30,-130],[40,-225],42,ST.gus.top2);at(40,-345,.5,popcorn);ell(c,40,-232,26,24,ST.gus.skin,7);c.beginPath();c.rect(-700,-700,1400,700-120+139);c.clip();
   head('gus',-190,-120,.94,{t,x:0,bd:1,hd:.35,m:talk(t,['g5']),smile:1.4,blush:1,lid:t<23.95?.3:0,px:0,tilt:-.1});c.restore()});
  if(!s2)bubble(['Best WORKOUT','of my LIFE!'],600,190,...pr(cam,850,250),shown(t,'g5',.25),{fs:78});
  else bubble(["I CAN'T FEEL",'MY LEGS!'],500,1465,540,1275,shown(t,'s2',.35),{fs:80});
 }else{ // Trainerin: jetzt ist sie dran
  const T=Math.min(t,30.6),fz=ease(A(t,30.6,.3));
  const up=back(A(T,27.3,.35)),in2=T>27.3,cam={x:1100,y:lerp(602,640,fz),z:in2?lerp(key(T,[[27.3,1.5],[27.7,1.3],[30.6,1.4]]),1.24,fz):key(T,[[25.6,1.35],[27.3,1.5]])},sw=T>28.75;let o;
  const h=sw?[hov(T,-178,162),-438+sin(T*34)*4]:[-150,-330];
  place(gym,'#35406e',cam,()=>{
   o={t:T,x:1100,y:GY,bd:1,hd:sw?cl(sin(T*3.1-1.4)*1.2,-.7,.7):in2?0:.5,m:talk(T,['c3','c4']),brow:sw?-1:in2?-.3:1,bup:in2?.6:0,eye:in2?1.25:1.05,pr:in2?10:17,px:sw?cl(sin(T*3.1-1.4)*1.4,-.9,.9):0,py:in2?1:0,vein:!in2,sweat:sw?1:0,aL:h,aR:sw?[104+sin(T*9)*12,-772]:[195,-540+sin(T*16)*20*(in2?0:1)],pR:sw?towel:null,noblink:in2,tilt:sw?sin(T*26)*.012:0};fig('bree',o);
   if(in2){at(1100,DY+(1-up)*900,DS,()=>desk(T,CQ,CJ));if(sw){c.save();c.translate(1100,GY);point('bree',-1,h,ST.bree.top2);c.restore()}}});
  if(!in2)bubble(['That is NOT','how this WORKS!'],540,215,...top(cam,o,30,180),shown(t,'c3',.25),{fs:84});
  else if(t<30.6){capbox(['YOUR TURN,','COACH.'],540,240,T<29.3?shown(T,'m2',.6):0,92);bubble(['Oh no.'],540,215,...(p=>[p[0]-20,p[1]+60])(top(cam,o,-60,150)),shown(T,'c4',.5),{fs:100})}
  if(t>30.6){const f=1-A(t,30.6,.25);c.fillStyle=`rgba(255,255,255,${f*.9})`;c.fillRect(0,0,W,H);const b=back(A(t,30.6,.25))*26;c.strokeStyle='#fff';c.lineWidth=b*2;c.strokeRect(0,0,W,H);c.strokeStyle=INK;c.lineWidth=8;c.strokeRect(b,b,W-2*b,H-2*b);
   sfx('WHICH MEME',540,190,-.04,A(t,31.1,.25),150,'#fff');sfx('IS THIS?',540,350,-.04,A(t,31.3,.25),150,'#ffd23f');sfx('TELL ME IN THE',540,1530,-.03,A(t,32.2,.25),108,'#fff');sfx('COMMENTS!',540,1665+sin(t*9)*6,-.03,A(t,32.35,.25),146,'#ffd23f')}
 }
 for(const s of [3.6,5.6,11.3,17.0,18.0,21.7,25.6])if(t>=s&&t<s+.1){c.fillStyle=`rgba(255,255,255,${.75*(1-(t-s)/.1)})`;c.fillRect(0,0,W,H)}
}

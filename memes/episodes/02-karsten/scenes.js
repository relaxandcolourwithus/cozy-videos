// Folge 02: Flur voller Umzugskartons
ST.kar={m:1,skin:'#ffcfa3',top:'#ffd23f',top2:'#dba90f',leg:'#3a63b8',shoe:'#e8432e',R:138,lab:[''],
 torso(){c.save();c.beginPath();c.rect(-97,-496,194,230);c.clip();c.fillStyle='#2f9e6b';for(let y=-470;y<-350;y+=46)c.fillRect(-120,y,240,20);c.restore();
  P(c,'#3a63b8',7,g=>{g.moveTo(-64,-440);g.lineTo(64,-440);g.lineTo(70,-360);g.lineTo(101,-345);g.lineTo(104,-272);g.quadraticCurveTo(0,-250,-104,-272);g.lineTo(-101,-345);g.lineTo(-70,-360);g.closePath()});
  for(const i of[-1,1]){P(c,'#3a63b8',6,g=>{g.moveTo(i*42,-430);g.lineTo(i*62,-508);g.lineTo(i*82,-502);g.lineTo(i*64,-430);g.closePath()});ell(c,i*52,-426,9,9,'#ffd23f',5)}
  P(c,'#5a82d6',6,g=>g.roundRect(-34,-400,68,52,10))},
 front(R,hd,fx){const p=[[-1.02,-.28,.27],[-1.0,-.7,.31],[-.66,-1.04,.36],[-.2,-1.2,.38],[.28,-1.2,.37],[.7,-1.0,.36],[1.0,-.68,.31],[1.02,-.28,.27],[-.36,-.86,.3],[.1,-.92,.32],[.5,-.8,.28]];
  for(const [x,y,r] of p)ell(c,x*R,y*R,r*R,r*R,'#2f6fdb',16);for(const [x,y,r] of p)ell(c,x*R,y*R,r*R,r*R,'#2f6fdb',0);
  for(const [x,y,r] of p)P(c,null,5,g=>g.arc(x*R,y*R,r*R*.5,.6,3.6))}};
ST.nina={skin:'#a86a42',top:'#ff7a5c',top2:'#d95a3e',leg:'#3b2a4a',shoe:'#ffd23f',R:132,lab:[''],
 back(R,hd){const p=[];for(let i=0;i<13;i++){const u=PI*.82+i/12*PI*1.36;p.push([Math.cos(u)*R*1.15-hd*14,sin(u)*R*1.15-26])}for(const [x,y] of p)ell(c,x,y,62,62,'#2a1a2e',16);for(const [x,y] of p)ell(c,x,y,62,62,'#2a1a2e',0);ell(c,0,-40,R*1.15,R*1.15,'#2a1a2e',0)},
 front(R,hd,fx){P(c,'#ffd23f',7,g=>{g.moveTo(-R*1.0,-R*.42);g.quadraticCurveTo(fx*.4,-R*1.0,R*1.0,-R*.42);g.lineTo(R*.94,-R*.72);g.quadraticCurveTo(fx*.4,-R*1.36,-R*.94,-R*.72);g.closePath()});
  ell(c,-hd*R*.93,58,13,13,'#ffd23f',6)},
 torso(){poly(c,[[-30,-506],[0,-460],[30,-506]],'#fff',6)}};
ST.spr={m:1,skin:'#f1b98d',top:'#33305a',top2:'#24213f',leg:'#24213f',shoe:'#111',R:136,lab:[''],
 torso(){poly(c,[[-46,-508],[0,-320],[46,-508]],'#fff',7);poly(c,[[0,-484],[-46,-510],[-46,-458]],'#e8262e',6);poly(c,[[0,-484],[46,-510],[46,-458]],'#e8262e',6);ell(c,0,-484,11,12,'#e8262e',6);for(const y of[-430,-392]){c.fillStyle=INK;c.beginPath();c.arc(0,y,6,0,7);c.fill()}},
 front(R,hd,fx){P(c,'#d5d8e6',8,g=>{g.moveTo(-R*1.05,-R*.1);g.bezierCurveTo(-R*1.2,-R*1.45,R*1.2,-R*1.5,R*1.05,-R*.1);g.quadraticCurveTo(R*.86,-R*.6,hd*R*.5,-R*.72);g.quadraticCurveTo(-R*.8,-R*.75,-R*1.05,-R*.1)});P(c,null,6,g=>{g.moveTo(hd*R*.5,-R*.72);g.quadraticCurveTo(-hd*R*.2,-R*1.2,-hd*R*.8,-R*.8)});
  const x=fx+hd*4,y=54;P(c,'#d5d8e6',6,g=>{g.moveTo(x,y-6);g.quadraticCurveTo(x-34,y-20,x-70,y-16);g.quadraticCurveTo(x-40,y+20,x,y+8);g.quadraticCurveTo(x+40,y+20,x+70,y-16);g.quadraticCurveTo(x+34,y-20,x,y-6)})}};
const mic=()=>{limb(c,[0,30],[0,0],[0,-30],22,'#444');ell(c,0,-62,36,42,'#c9cddd',7);for(let i=-1;i<2;i++)P(c,null,4,g=>{g.moveTo(-30,-62+i*18);g.lineTo(30,-62+i*18)})};
const tz=()=>{c.save();c.rotate(-.1);poly(c,[[-128,-118],[128,-118],[128,4],[-128,4]],'#fff',8);c.fillStyle='#3fae6a';c.fillRect(-124,-114,248,28);c.fillRect(-124,-24,248,24);c.font='37px Anton';c.textAlign='center';c.textBaseline='middle';c.fillStyle=INK;c.fillText('TRAUBENZUCKER',0,-54);c.restore()};
const shoe=col=>()=>{c.save();c.translate(0,-20);P(c,col,8,g=>{g.moveTo(-58,-118);g.lineTo(14,-118);g.lineTo(18,-56);g.quadraticCurveTo(96,-44,100,6);g.lineTo(-62,6);g.closePath()});poly(c,[[-66,4],[106,4],[104,28],[-66,28]],'#fff',7);for(let i=0;i<3;i++)P(c,'#fff',7,g=>{g.moveTo(2,-88+i*20);g.lineTo(32,-84+i*20)});ell(c,-24,-44,29,29,'#fff',6);c.fillStyle=INK;c.font='42px Anton';c.textAlign='center';c.textBaseline='middle';c.fillText('L',-24,-43);c.restore()};
const kissen=k=>()=>{c.save();c.translate(k*40,-10);c.rotate(k*.12);P(c,'#ffd9e6',9,g=>{g.moveTo(-100,-104);g.quadraticCurveTo(0,-74,100,-104);g.quadraticCurveTo(76,0,100,104);g.quadraticCurveTo(0,74,-100,104);g.quadraticCurveTo(-76,0,-100,-104)});for(const x of[-44,0,44])P(c,'#ff8fb0',0,g=>g.roundRect(x-9,-72,18,144,9));c.restore()};
/* Raum */
const RW=5700,RO=700,room0=createCanvas(RW,2900);{const m=c0=>0,g=room0.getContext('2d');g.translate(0,RO);
 g.fillStyle='#8fd3c4';g.fillRect(0,-RO,RW,1700);g.fillStyle='#a5e0d2';for(let x=0;x<RW;x+=120)g.fillRect(x,-RO,60,1700);
 g.fillStyle='#fff';g.font='40px Anton';
 for(let x=30;x<RW;x+=120)for(let y=-660;y<760;y+=150){g.fillStyle='rgba(255,255,255,.55)';g.beginPath();g.arc(x,y+(x/120%2|0)*75,9,0,7);g.fill()}
 poly(g,[[-10,800],[RW+10,800],[RW+10,860],[-10,860]],'#fff',7);
 g.fillStyle='#d99a62';g.fillRect(0,864,RW,1400);g.lineWidth=5;g.strokeStyle='rgba(27,20,48,.28)';for(let r=0;r<9;r++){const y=864+r*34+r*r*13;g.beginPath();g.moveTo(0,y);g.lineTo(RW,y);g.stroke();for(let x=(r%2)*170;x<RW;x+=340){g.beginPath();g.moveTo(x+rnd(r*9+x)*90,y);g.lineTo(x+rnd(r*9+x)*90,y+34+r*26);g.stroke()}}
 g.strokeStyle=INK;g.lineWidth=7;g.beginPath();g.moveTo(0,862);g.lineTo(RW,862);g.stroke();
 const door=(x,col)=>{poly(g,[[x-30,40],[x+390,40],[x+390,860],[x-30,860]],'#fff',8);poly(g,[[x,70],[x+360,70],[x+360,860],[x,860]],col,7);for(const [a,b] of[[110,300],[480,300]])poly(g,[[x+45,a],[x+315,a],[x+315,a+b],[x+45,a+b]],null,6);ell(g,x+322,460,18,18,'#ffd23f',6)};
 door(130,'#e8637a');door(1650,'#6c6fc9');door(2900,'#f2a23a');
 const win=x=>{poly(g,[[x,60],[x+430,60],[x+430,500],[x,500]],'#fff',8);poly(g,[[x+24,84],[x+406,84],[x+406,476],[x+24,476]],'#7cc6ff',6);ell(g,x+150,330,70,34,'#fff',0);ell(g,x+215,310,70,44,'#fff',0);poly(g,[[x+206,84],[x+224,84],[x+224,476],[x+206,476]],'#fff',5);poly(g,[[x-24,500],[x+454,500],[x+454,530],[x-24,530]],'#fff',7)};
 win(1130);win(2330);win(3480);
 const pic=(x,y,w,h,cc,r)=>{g.save();g.translate(x,y);g.rotate(r);poly(g,[[0,0],[w,0],[w,h],[0,h]],'#7a3550',7);poly(g,[[22,22],[w-22,22],[w-22,h-22],[22,h-22]],cc,5);P(g,'#58b27a',5,q=>{q.moveTo(22,h-22);q.lineTo(w*.4,h*.4);q.lineTo(w*.62,h*.68);q.lineTo(w*.76,h*.5);q.lineTo(w-22,h-22);q.closePath()});ell(g,w*.75,h*.28,18,18,'#ffd23f',5);g.restore()};
 pic(640,170,300,230,'#ffe0b0',-.05);pic(2060,200,210,260,'#ffc9d6',.06);pic(4760,130,260,210,'#ffe0b0',-.04);pic(5160,250,240,280,'#cfe3ff',.05);
}
const stack=()=>{mbox(860,900,280,230,'KÜCHE');mbox(880,670,220,170,'BAD');mbox(2160,890,260,200,'KRAM');mbox(3990,900,0.1,0.1);mbox(5150,905,300,240,'BÜCHER');mbox(5170,665,220,160,'TASSEN')};
function room(cam,f){c.fillStyle='#8fd3c4';c.fillRect(0,0,W,H);inC(cam,()=>{c.imageSmoothingEnabled=true;const w=W/cam.z+40,h=H/cam.z+40,x=cl(cam.x-w/2,0,RW-w),y=Math.max(-RO,cam.y-h/2);c.drawImage(room0,x,y+RO,w,h,x,y,w,h);stack();if(f)f()})}
const PX=4340; // Haufen und Wandabdruck
const dent=a=>{if(a<=0)return;c.save();c.translate(PX,330);const g='#7d6a94';
 for(let i=0;i<13;i++){const u=i/13*2*PI+.2,r=300+rnd(i)*110;P(c,null,8,q=>{q.moveTo(Math.cos(u)*150,sin(u)*170+60);q.lineTo(Math.cos(u+.12)*r*.75,sin(u+.12)*r*.78+60);q.lineTo(Math.cos(u-.02)*r,sin(u-.02)*r+60)})}
 for(const [ww,cc] of[[1,INK],[0,g]]){const e=ww*14;for(const i of[-1,1]){const l=(p,w)=>{c.beginPath();c.moveTo(...p[0]);c.quadraticCurveTo(...p[1],...p[2]);c.lineWidth=w+e*2;c.lineCap='round';c.strokeStyle=cc;c.stroke()};l([[i*70,170],[i*160,150],[i*225,20]],54);l([[i*42,350],[i*70,440],[i*95,540]],62)}
  c.fillStyle=cc;c.beginPath();c.ellipse(0,0,150+e,146+e,0,0,7);c.fill();for(const [x,y] of[[-105,-90],[-40,-130],[40,-130],[105,-90]]){c.beginPath();c.arc(x,y,54+e,0,7);c.fill()}c.beginPath();c.roundRect(-104-e,140-e,208+e*2,250+e*2,40);c.fill()}
 c.restore()};
const pile=(t,j=0)=>{const w=i=>j*sin(t*46+i*2)*7;mbox(PX-262,1075+w(1),250,190,'DECKEN',{r:-.05});mbox(PX+272,1080+w(2),270,210,'KISSEN',{r:.06});mbox(PX+250,872+w(5),180,130,'',{r:-.12});mbox(PX-10,1110+w(3),300,240,'KUSCHELTIERE',{r:w(4)*.004});};
const dust=(x,y,u,n=10,R=300)=>{if(u<=0||u>=1)return;c.save();c.globalAlpha=1-u;for(let i=0;i<n;i++){const a=i/n*2*PI+.3,r=R*back(u)*(.7+.4*rnd(i));ell(c,x+Math.cos(a)*r,y+sin(a)*r*.7,60*(1-u*.4),52*(1-u*.4),'#fff',7)}c.restore()};
const stars=(x,y,t)=>{for(let i=0;i<5;i++){const u=t*4+i*2*PI/5;c.save();c.translate(x+Math.cos(u)*175,y+sin(u)*42);c.rotate(t*3);P(c,'#ffd23f',6,g=>{for(let k=0;k<10;k++){const r=k%2?12:29,a=k*PI/5;k?g.lineTo(Math.cos(a)*r,sin(a)*r):g.moveTo(r,0)}g.closePath()});c.restore()}};
const rec=t=>{c.lineWidth=9;c.strokeStyle='#fff';c.lineCap='butt';for(const [x,y,a,b] of[[50,140,1,1],[1030,140,-1,1],[50,1590,1,-1],[1030,1590,-1,-1]]){c.beginPath();c.moveTo(x+a*80,y);c.lineTo(x,y);c.lineTo(x,y+b*80);c.stroke()}
 if(t*1.6%1<.65)ell(c,104,196,19,19,'#ff2f3e',5);c.font='48px Anton';c.textAlign='left';c.textBaseline='middle';c.lineWidth=11;c.strokeStyle=INK;c.lineJoin='round';c.strokeText('REC',138,198);c.fillStyle='#fff';c.fillText('REC',138,198)};
const split=(t,id,s2,a,b,...r)=>bubble(t<s2?a:b,...r.slice(0,4),t<s2?shown(t,id):Math.min(A(t,s2),shown(t,id)),r[4]);
function frame(t){c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;
 if(t<3.12){ // Karsten kramt im Karton, dann Blick ins Leere
  const st=t>2.45,cam={x:1010,y:575,z:st?key(t,[[2.45,1.3],[3.1,1.55]]):key(t,[[0,1.22],[2.45,1.3]],x=>x)},m=talk(t,['k1']);let o;
  room(cam,()=>{o={t:st?2.45:t,x:1010,y:GY,bd:1,hd:st?0:.7,m,brow:st?0:.3,smile:0,px:st?0:.6,py:st?0:.7,pr:st?6:17,eye:st?1.35:1,bup:st?1:.3,tilt:st?0:sin(t*5)*.03,aL:[-88,-330],aR:[98,-330+(st?0:sin(t*11)*12)],noblink:1};fig('kar',o);mbox(1016,GY-215,250,165,'KRAM',{open:1});for(const i of[-1,1])ell(c,1016+i*128,GY-285,27,25,'#ffcfa3',7)});
  split(t,'k1',1.42,['Also, das Einzige,','was mich wundert:'],['Warum sind','hier nur …'],622,300,...top(cam,o,30,200),{fs:74});
  if(!st)sfx('DIESE SZENE KENNST DU!',540,1480,-.03,A(t+.1,0),104,'#ffd23f');
  rec(t);
 }else if(t<5.5){ // Sprint
  const x=key(t,[[3.12,1010],[3.4,1130],[5.5,4250]],u=>u*u*.35+u*.65),cam={x:x+60,y:575+sin(t*40)*5,z:1.02};
  room(cam,()=>{const u=t-3.12;mbox(1016+u*260,GY-215-sin(cl(u*1.7)*PI)*230+cl(u*1.7)*200,250,165,'KRAM',{open:1,r:u*2.2});
   fig('nina',{t,x:2380,y:GY-40,s:.98,bd:x>2380?1:-1,hd:cl((x-2380)/260,-1,1),eye:1.3,pr:11,bup:1,m:.5,aL:[-150,-430],aR:[150,-430],noblink:1});
   const q=sin(t*24);fig('kar',{t,x,y:GY+25,bd:1,hd:.75,lean:.2,walk:1.25,ph:t*24,eye:1.3,pr:6,px:0,bup:.6,smile:0,aL:[-120-q*90,-400+q*60],aR:[120+q*90,-400+q*60],noblink:1})});
  for(let i=0;i<16;i++){const y=rnd(i+3)*1750+60,w=260+rnd(i)*360,xx=W+300-((t*3600+rnd(i+20)*2400)%2400);c.fillStyle='rgba(255,255,255,.75)';c.fillRect(xx,y,w,7+rnd(i+8)*9)}
  capbox(['Was ist denn','mit KARSTEN los?'],540,380,Math.min(A(t,3.7),1),100);rec(t);
 }else if(t<8.58){ // Aufprall
  const sh=(1-A(t,5.5,.5))*22,cam={x:PX+sin(t*90)*sh,y:key(t,[[5.5,560],[6.2,560],[7,600]])+Math.cos(t*80)*sh,z:key(t,[[5.5,1.18],[7,1.02],[8.5,1.08]])};
  const sl=key(t,[[6.12,0],[6.78,1]],u=>u*u),fl=t<5.62?1-A(t,5.5,.12):0;
  room(cam,()=>{dent(A(t,5.5,.05));dust(PX,470,(t-5.5)/.7,12,430);
   if(sl<1){c.save();c.beginPath();c.rect(PX-900,-900,1800,1930);c.clip();c.translate(0,sl*560);fig('kar',{t:5.5,x:PX,y:985,s:1+fl*.35,bd:1,hd:0,dizzy:1,eye:1.2,m:.5,mw:1.2,aL:[-225,-640],aR:[225,-640],tilt:.06,noblink:1});c.restore()}
   else{for(const i of[-1,1]){const w=sin(t*7+i)*8;limb(c,[PX+20+i*50,1000],[PX+20+i*60,900],[PX+20+i*72+w,765],46,'#3a63b8');P(c,'#e8432e',7,g=>{g.ellipse(PX+20+i*72+w,735,44,58,i*.25,0,7)})}}
   pile(t,t>6.7&&t<7.3?1-(t-6.7)/.6:0);dust(PX,900,(t-6.72)/.6,9,330);if(t>7)stars(PX+20,660,t)});
  if(t<6.75)sfx('RUMMS!',540,330,-.08,A(t,5.5,.15),250,'#ff4b3e');
  capbox(['Das sieht GAR NICHT','gut aus.'],540,330,t>6.95?shown(t,'n2',.6):0,86);
 }else if(t<11.4){ // Nina beschwert sich
  burst('#ff8a3c','#ffa35f',t);const cam={x:0,y:-590,z:key(t,[[8.58,1.4],[11.3,1.65]])},m=talk(t,['f1']);
  const o={t,x:-60,y:0,bd:1,hd:.7,m,brow:.8,eye:1.05,px:.8,py:-.5,vein:1,aR:[215+sin(t*14)*12*m,-620],aL:[-140,-300],lean:.03+m*.02,tilt:sin(t*8)*.03*m};inC(cam,()=>fig('nina',o));
  const s2=10.0;split(t,'f1',s2,['Fragen Sie doch','nicht MICH!'],['Sie stehen direkt','DANEBEN!'],540,300,...top(cam,o,60,205),{fs:78});
 }else if(t<13.5){ // Sprecher sichtbar
  const p=key(t,[[11.4,4400],[11.75,4830]]),cam={x:p,y:585,z:1.3},m=talk(t,['n3']);let o;
  room(cam,()=>{dent(1);pile(t);o={t,x:4830,y:GY,bd:-1,hd:key(t,[[11.4,.4],[11.9,-.4]]),m,brow:-.6,bup:.7,eye:1.15,pr:12,px:-.4,sweat:t>12?1:0,shrug:.6,aL:[-120,-440],pL:mic,aR:[205,-430+sin(t*9)*10],noblink:1};fig('spr',o)});
  capbox(t<12.2?['Ich?']:['Ich bin hier nur','der SPRECHER.'],540,320,t<12.2?shown(t,'n3'):Math.min(A(t,12.2),shown(t,'n3')),90);
 }else if(t<20.75){ // Drei im Raum
  const g=t<16.05,h=t>=18.5;const cam=g?{x:4190,y:585,z:key(t,[[13.5,1.12],[16,1.18]])}:h?{x:4150,y:575,z:1.12}:{x:PX,y:505,z:key(t,[[16.05,1.25],[18.4,1.32]])};
  const up=key(t,[[16.08,0],[16.4,1]],back);let on,ok;
  room(cam,()=>{dent(1);if(!g){ok={t,x:PX+(h?40:0),y:1035+430*(1-up),bd:-1,hd:h?-.8:0,m:talk(t,['k2']),dizzy:t<17.05,eye:1.1,smile:h?1:0,px:h?-1:0,brow:-.5,bup:.4,aR:t<18.5?[190,-740+sin(t*12)*18]:[150,-430],aL:h?[-170,-420]:[-150,-430],noblink:t<17.1};fig('kar',ok);
     c.save();c.translate(ok.x,ok.y-655-165);c.rotate(-.12);if(!h)mbox(0,20,190,85,'',{});c.restore()}
   else{limb(c,[PX+30,960],[PX+60,860],[PX+50+sin(t*6)*14,740],44,'#dba90f');ell(c,PX+50+sin(t*6)*14,716,34,34,'#ffcfa3',7)}
   pile(t,t>16&&t<16.5?1:0);
   if(g||h){on={t,x:h?3905:3925,y:GY+25,bd:1,hd:.9,m:talk(t,['f2','f3']),smile:1,brow:g?.2:-.2,px:.9,py:g?.7:0,bup:.3,lean:g?.06:.02,aR:h?[205,-440]:[165,-430],pR:h?tz:null,aL:[-120,-290]};fig('nina',on)}});
  if(g)split(t,'f2',14.95,['Dann frage ich ihn','eben SELBST.'],['Karsten,','was ist los?'],500,310,...top(cam,on,20,205),{fs:78});
  else if(!h)split(t,'k2',17.05,['UNTERZUCKER!'],['Hat jemand','Traubenzucker?'],510,290,...top(cam,ok,0,270),{fs:82});
  else split(t,'f3',19.35,['Na klar!'],['Und jetzt kurz','HINSETZEN.'],480,310,...top(cam,on,20,205),{fs:84});
 }else if(t<24.62){ // Sitzt und isst
  const cam={x:PX,y:600,z:key(t,[[20.75,1.0],[21.2,1.1],[23.1,1.12],[24.5,1.5]])},hp=t>22.6;let o;const mm=talk(t,['k3','k4']);
  room(cam,()=>{dent(1);const e={t,y:GY-35,smile:1,s:.92};fig('nina',{...e,x:PX-335,bd:1,hd:.7,aR:[110,-330],aL:[-110,-290]});fig('spr',{...e,x:PX+335,bd:-1,hd:-.7,aL:[-110,-440],pL:mic,aR:[110,-290]});
   mbox(PX,GY+48,300,205,'');o={t,x:PX,y:GY+75,sit:1,bd:1,hd:t>23.1?.35:.1,m:mm||(t<21?.3*Math.abs(sin(t*22)):0),smile:1.3,blush:.8,eye:1.05,bup:t>23.1?.9:.4,brow:t>23.1?.5:0,py:t>23.1?.6:0,aR:t>23.1?[70,-545]:[150,-420],pR:t>23.1?null:()=>at(0,-8,.72,tz),aL:[-130,-330]};fig('kar',o);
   if(t>20.9&&t<23.1)for(let i=0;i<7;i++){const u=(t*.7+i/7)%1;at(PX-230+i*77,520-u*330,.6*(1-u)+.2,()=>P(c,'#fff6b8',7,g=>{g.moveTo(0,-46);g.quadraticCurveTo(6,-6,46,0);g.quadraticCurveTo(6,6,0,46);g.quadraticCurveTo(-6,6,-46,0);g.quadraticCurveTo(-6,-6,0,-46)}))}});
  const dn=top(cam,o,20,60);
  split(t,'k3',21.95,['Ah, viel BESSER.'],['Alles wieder gut!'],540,390,...dn,{fs:86});
  bubble(['Aber eine Sache','wundert mich','IMMER NOCH …'],540,330,...dn,shown(t,'k4',.1),{fs:78});
 }else if(t<26.5){ // Panik mit Kissen
  const cam={x:PX+sin(t*50)*4,y:585,z:1.02},q=back(A(t,24.68,.3)),mm=Math.max(.3,talk(t,['f4']));
  room(cam,()=>{dent(1);const e={t,y:GY+20,m:mm,eye:1.35,pr:9,bup:1,brow:-.6,noblink:1,sweat:1};
   mbox(PX,GY+10,300,205,'');fig('kar',{t,x:PX,y:GY+35,sit:1,s:.95,bd:1,hd:sin(t*5)*.6,smile:-.3,bup:.5,eye:1.05,aL:[-120,-330],aR:[120,-330]});
   fig('nina',{...e,x:lerp(PX-900,PX-345,q),bd:1,hd:.8,lean:.06,aR:[95,-350],pR:kissen(1),aL:[-140,-540]});fig('spr',{...e,x:lerp(PX+900,PX+345,q),bd:-1,hd:-.8,lean:-.06,aL:[-95,-350],pL:kissen(-1),aR:[140,-540]})});
  bubble(['BITTE NICHT','RENNEN!'],540,300,310,610,A(t,24.9),{fs:88,spiky:1});
 }else{ // Aufloesung und Ratefrage
  const T=Math.min(t,28.8),cl2=T<28.1;
  if(cl2){burst('#39c5bb','#62d9cf',t);const cam={x:0,y:-590,z:key(t,[[26.5,1.4],[28,1.55]])},r=back(A(t,27.65,.25)),sw=sin(t*12)*10;
   const o={t,x:0,y:0,bd:1,hd:0,m:talk(t,['k5']),brow:-.4,bup:.9,eye:1.15,px:0,aL:[lerp(-130,-215,r),lerp(-300,-560,r)+sw*r],aR:[lerp(130,190,r),lerp(-300,-560,r)-sw*r],pL:shoe('#e8637a'),pR:shoe('#6c6fc9')};inC(cam,()=>fig('kar',o));
   bubble(['Warum sind hier nur','LINKE Schuhe drin?'],540,300,...top(cam,o,20,205),shown(t,'k5',.3),{fs:80});
  }else{const cam={x:PX,y:585,z:key(t,[[28.8,1.02],[END,1.06]])};
   room(cam,()=>{dent(1);fig('nina',{t:T,x:PX-325,y:GY,s:.94,bd:1,hd:.6,lid:.5,px:0,smile:-.6,aR:[95,-300],aL:[-105,-290],noblink:1});fig('spr',{t:T,x:PX+325,y:GY,s:.94,bd:-1,hd:-.6,eye:1.25,pr:10,m:.45,bup:.9,aL:[-120,-440],pL:mic,aR:[105,-290],noblink:1});
    fig('kar',{t:T,x:PX,y:GY+45,bd:1,hd:.2,smile:1.4,blush:.6,eye:1.1,bup:.6,aL:[-165,-420],aR:[150,-420],pL:shoe('#e8637a'),pR:shoe('#6c6fc9'),noblink:1})});
  }
  if(t>28.8){const f=1-A(t,28.8,.25);c.fillStyle=`rgba(255,255,255,${f*.9})`;c.fillRect(0,0,W,H);const b=back(A(t,28.8,.25))*26;c.strokeStyle='#fff';c.lineWidth=b*2;c.strokeRect(0,0,W,H);c.strokeStyle=INK;c.lineWidth=8;c.strokeRect(b,b,W-2*b,H-2*b);
   sfx('WELCHES MEME',540,235,-.04,A(t,29.35,.25),150,'#fff');sfx('IST DAS?',540,415,-.04,A(t,29.5,.25),170,'#ffd23f');sfx('SCHREIB ES IN DIE',540,1500,-.03,A(t,30.9,.25),104,'#fff');sfx('KOMMENTARE!',540,1630+sin(t*9)*6,-.03,A(t,31.0,.25),140,'#ffd23f')}
 }
 for(const s of [5.5,8.58,11.4,16.05,24.62,26.5])if(t>=s&&t<s+.1){c.fillStyle=`rgba(255,255,255,${.75*(1-(t-s)/.1)})`;c.fillRect(0,0,W,H)}
}

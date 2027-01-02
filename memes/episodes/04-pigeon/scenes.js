// Folge 04: Vogelkundler im Park, beleidigter Schmetterling, Igel im Blumentopf, Tauben-Gremium
ST.finn={m:1,skin:'#f4bd95',top:'#d9773a',top2:'#b85f29',leg:'#6b5a3a',shoe:'#4a2f22',R:138,lab:[''],
 torso(){for(const i of[-1,1])P(c,'#7f9a3c',7,g=>{g.moveTo(i*58,-512);g.quadraticCurveTo(i*112,-505,i*108,-430);g.lineTo(i*98,-360);g.lineTo(i*104,-274);g.lineTo(i*34,-264);g.lineTo(i*26,-400);g.closePath()});for(const i of[-1,1])P(c,'#98b44e',5,g=>g.rect(i*68-24,-340,48,44));
  P(c,null,8,g=>{g.moveTo(-52,-510);g.lineTo(-26,-440);g.moveTo(52,-510);g.lineTo(26,-440)});for(const i of[-1,1]){P(c,'#3a4064',7,g=>g.roundRect(i*25-21,-452,42,66,10));ell(c,i*25,-386,23,13,'#9fd8ff',6)}},
 front(R,hd,fx,o){const mx=fx+hd*4,my=R*.62;P(c,'#c8491f',8,g=>{g.moveTo(-R*1.04,-8);g.lineTo(-R*.86,-4);g.quadraticCurveTo(-R*.74,40,mx-76,44);g.quadraticCurveTo(mx,20,mx+76,44);g.quadraticCurveTo(R*.78,40,R*.86,-4);g.lineTo(R*1.04,-8);g.bezierCurveTo(R*1.12,R*.9,R*.6,R*1.3,fx+30,R*1.62);g.lineTo(fx,R*1.42);g.lineTo(fx-26,R*1.6);g.bezierCurveTo(-R*.6,R*1.3,-R*1.12,R*.9,-R*1.04,-8);g.closePath();g.moveTo(mx+62,my+4);g.ellipse(mx,my+4,62,48,0,0,2*PI,true)});
  // Anglerhut
  P(c,'#5d8f86',8,g=>{g.moveTo(-R*.84,-R*.82);g.quadraticCurveTo(-R*.78,-R*1.62,-R*.3,-R*1.6);g.quadraticCurveTo(0,-R*1.52,R*.3,-R*1.6);g.quadraticCurveTo(R*.78,-R*1.62,R*.84,-R*.82);g.closePath()});
  P(c,'#3f6b64',7,g=>{g.moveTo(-R*.85,-R*1.02);g.quadraticCurveTo(0,-R*1.18,R*.85,-R*1.02);g.lineTo(R*.87,-R*.82);g.lineTo(-R*.87,-R*.82);g.closePath()});
  P(c,'#6ea59b',8,g=>{g.moveTo(-R*1.38,-R*.62);g.quadraticCurveTo(-R*.9,-R*.98,0,-R*.98);g.quadraticCurveTo(R*.9,-R*.98,R*1.38,-R*.62);g.quadraticCurveTo(0,-R*.84,-R*1.38,-R*.62)})}};
ST.rae={skin:'#b97a4e',top:'#e9dcb0',top2:'#cfc08c',leg:'#3d5b3a',shoe:'#5a3420',R:132,lab:[''],
 back(R,hd){P(c,'#2a1c2e',8,g=>{g.moveTo(-R*1.06,-R*.4);g.bezierCurveTo(-R*1.3,R*.4,-R*1.2,R*1.1,-R*.8,R*1.25);g.lineTo(R*.8,R*1.25);g.bezierCurveTo(R*1.2,R*1.1,R*1.3,R*.4,R*1.06,-R*.4);g.closePath()})},
 torso(){P(c,null,5,g=>{g.moveTo(0,-490);g.lineTo(0,-266)});poly(c,[[-46,-512],[0,-470],[46,-512],[30,-440],[0,-466],[-30,-440]],'#d4493f',6);P(c,'#ffd23f',6,g=>{for(let i=0;i<10;i++){const r=i%2?12:27,a=-PI/2+i*PI/5;g.lineTo(58+Math.cos(a)*r,-400+sin(a)*r)}g.closePath()});P(c,'#5a3420',6,g=>g.rect(-103,-296,206,30));P(c,'#ffd23f',5,g=>g.rect(-22,-300,44,38))},
 front(R,hd,fx){P(c,'#2a1c2e',8,g=>{g.moveTo(-R*1.05,R*.1);g.lineTo(-R*1.02,-R*.8);g.lineTo(R*1.02,-R*.8);g.lineTo(R*1.05,R*.1);g.quadraticCurveTo(R*.92,-R*.5,fx*.4,-R*.66);g.quadraticCurveTo(-R*.92,-R*.5,-R*1.05,R*.1)});
  P(c,'#a5713c',8,g=>{g.moveTo(-R*.74,-R*.86);g.lineTo(-R*.6,-R*1.5);g.quadraticCurveTo(-R*.3,-R*1.78,0,-R*1.6);g.quadraticCurveTo(R*.3,-R*1.78,R*.6,-R*1.5);g.lineTo(R*.74,-R*.86);g.closePath()});P(c,'#5a3420',6,g=>{g.moveTo(-R*.72,-R*1.06);g.lineTo(R*.72,-R*1.06);g.lineTo(R*.76,-R*.84);g.lineTo(-R*.76,-R*.84);g.closePath()});
  ell(c,0,-R*.82,R*1.5,R*.17,'#bd8449',8)}};
/* ---------- Requisiten ---------- */
const palm=(col='#f4bd95',u=0)=>()=>{c.save();c.rotate(-.12+u);for(const[x,y]of[[66,-26],[76,-6],[72,14],[58,32]])limb(c,[8,y*.5],[x*.6,y+6],[x,y-6],19,col);limb(c,[0,-6],[10,-40],[26,-56],20,col);c.fillStyle=col;c.beginPath();c.ellipse(14,0,34,26,0,0,7);c.fill();c.restore()};
const book=(r=PI,s=1)=>()=>{c.save();c.rotate(r);c.scale(s,s);poly(c,[[-92,-122],[100,-122],[100,122],[-92,122]],'#fff6dc',7);poly(c,[[-104,-132],[88,-132],[88,112],[-104,112]],'#2f6fd0',8);c.fillStyle='#24579f';c.fillRect(-100,-128,24,236);c.fillStyle='#fff';c.font='70px Anton';c.textAlign='center';c.textBaseline='middle';c.fillText('BIRDS',4,-76);c.save();c.translate(-4,100);c.scale(.215,.215);pigeon(0,{hd:1});c.restore();c.restore()};
function bfly(t,o={}){const f=.62+.38*Math.abs(sin(t*(o.sp||9)));
 for(const i of[-1,1]){c.save();c.scale(i*f,1);P(c,'#8a4fd0',9,g=>{g.moveTo(14,20);g.bezierCurveTo(60,40,200,30,190,130);g.bezierCurveTo(180,210,60,190,14,70);g.closePath()});ell(c,118,122,30,30,'#ffd23f',6);
  P(c,'#b06cf0',9,g=>{g.moveTo(14,10);g.bezierCurveTo(30,-150,170,-250,246,-180);g.bezierCurveTo(300,-90,190,40,14,40);g.closePath()});ell(c,178,-118,42,38,'#ff7fc4',6);ell(c,178,-118,16,15,'#fff',0);ell(c,96,-50,20,18,'#ffd23f',5);c.restore()}
 P(c,'#4a2f6b',8,g=>g.ellipse(0,80,28,88,0,0,7));for(const y of[60,92,124])P(c,null,5,g=>{g.moveTo(-22,y);g.quadraticCurveTo(0,y+12,22,y)});
 for(const i of[-1,1]){P(c,null,8,g=>{g.moveTo(i*22,-82);g.quadraticCurveTo(i*30,-150,i*70,-160)});ell(c,i*72,-160,13,13,'#ffd23f',6)}
 ell(c,0,-34,68,64,'#ffd9a8',8);const e=o.eye??1,hd=o.px||0;
 for(const i of[-1,1]){const bl=(t%2.7<.1);ell(c,i*28,-46,22,bl?3:26*e,'#fff',6);if(!bl){c.save();c.beginPath();c.ellipse(i*28,-46,20,24*e,0,0,7);c.clip();c.fillStyle=INK;c.beginPath();c.arc(i*28+hd*9,-44+(o.py||0)*8,10,0,7);c.fill();if(o.lid){c.fillStyle='#e8b98a';c.fillRect(i*28-30,-80,60,10+46*o.lid)}c.restore();if(o.lid)P(c,null,6,g=>{const y=-70+46*o.lid;g.moveTo(i*28-21,y);g.lineTo(i*28+21,y)})}
  const b=o.brow||0;P(c,null,9,g=>{g.moveTo(i*28-20,-84+b*i*11);g.lineTo(i*28+20,-84-b*i*11)});P(c,null,5,g=>{g.moveTo(i*46,-58);g.lineTo(i*60,-68)})}
 const m=o.m||0;if(m>.08){ell(c,0,2,12+m*12,5+m*17,'#7a1f3a',6)}else P(c,null,6,g=>{const s=o.smile||0;g.moveTo(-15,2-s*5);g.quadraticCurveTo(0,2+s*10,15,2-s*5)});
 if(o.arms)for(const i of[-1,1])limb(c,[i*22,48],[i*84,90],[i*30,104],10,'#4a2f6b')}
/* Taube: Fuesse bei 0,0, etwa 560 hoch, hd = Blickrichtung */
function pigeon(t,o={}){const hd=o.hd??1,bob=sin(t*6)*4;c.save();c.scale(hd,1);
 for(const x of[-34,40]){limb(c,[x,-120],[x,-60],[x,-14],14,'#ff7a6b');for(const d of[-34,0,36])limb(c,[x,-12],[x+d*.5,-8],[x+d,0],10,'#ff7a6b')}
 poly(c,[[-130,-210],[-330,-120],[-318,-76],[-120,-110]],'#6b7594',8);
 P(c,'#9aa5c4',10,g=>{g.moveTo(60,-430);g.bezierCurveTo(190,-360,190,-90,10,-92);g.bezierCurveTo(-120,-90,-210,-170,-180,-230);g.bezierCurveTo(-120,-290,-90,-340,-66,-430);g.closePath()});
 P(c,'#37b58f',8,g=>{g.moveTo(-76,-440);g.lineTo(78,-440);g.quadraticCurveTo(140,-360,148,-310);g.quadraticCurveTo(20,-260,-112,-330);g.closePath()});P(c,'#9a5bd0',0,g=>{g.moveTo(-98,-348);g.quadraticCurveTo(20,-286,144,-326);g.lineTo(138,-350);g.quadraticCurveTo(20,-318,-90,-372);g.closePath()});
 if(!o.wing){P(c,'#7d88aa',8,g=>{g.moveTo(40,-300);g.bezierCurveTo(70,-170,-60,-120,-240,-130);g.bezierCurveTo(-170,-200,-90,-310,40,-300)});for(const k of[0,1])P(c,null,9,g=>{g.moveTo(-10+k*-60,-150-k*6);g.lineTo(14-k*62,-220+k*14)})}
 if(o.bow){c.save();c.translate(64,-330);poly(c,[[0,0],[-52,-34],[-52,34]],'#e8323c',7);poly(c,[[0,0],[52,-34],[52,34]],'#e8323c',7);ell(c,0,0,15,17,'#b81f2a',6);c.restore()}
 c.save();c.translate(10+bob,-480);ell(c,0,0,112,106,'#8792b4',9);
 const bk=o.m||0;P(c,'#3c4157',8,g=>{g.moveTo(86,12);g.lineTo(176,30+bk*6);g.quadraticCurveTo(150,40+bk*44,92,44+bk*34);g.closePath()});P(c,'#525a78',8,g=>{g.moveTo(84,-16);g.quadraticCurveTo(160,-14,186,30);g.quadraticCurveTo(130,30,86,28);g.closePath()});ell(c,92,-12,26,16,'#fff',6);
 for(const[x,r]of[[-14,38],[56,34]]){ell(c,x,-32,r,r+4,'#ffae2e',8);c.fillStyle=INK;c.beginPath();c.arc(x+(o.px??.3)*12,-32+(o.py||0)*14,15,0,7);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(x+(o.px??.3)*12+5,-38+(o.py||0)*14,5,0,7);c.fill();if(o.lid){c.save();c.beginPath();c.ellipse(x,-32,r-3,r+1,0,0,7);c.clip();c.fillStyle='#6b7594';c.fillRect(x-50,-80,100,8+80*o.lid);c.restore();P(c,null,7,g=>{const y=-72+80*o.lid;g.moveTo(x-r,y);g.lineTo(x+r,y)})}}
 if(o.mono){P(c,'rgba(190,235,255,.25)',11,g=>g.arc(56,-32,46,0,7));c.lineWidth=5;c.strokeStyle='#ffd23f';c.beginPath();c.arc(56,-32,46,0,7);c.stroke();P(c,null,5,g=>{g.moveTo(64,14);g.quadraticCurveTo(40,90,-30,120)})}
 if(o.top){poly(c,[[-82,-84],[-72,-226],[66,-226],[74,-84]],'#2a2340',8);poly(c,[[-80,-112],[74,-112],[74,-84],[-82,-84]],'#e8323c',6);P(c,'#2a2340',8,g=>g.ellipse(-4,-82,128,20,0,0,7))}
 c.restore();
 if(o.wing){const a=o.wa||0;c.save();c.translate(70,-270);c.rotate(a);for(const[x,y]of[[300,-96],[322,-54],[316,-10],[284,30]])limb(c,[120,0],[210,y*.6],[x,y],32,'#6b7594');P(c,'#7d88aa',9,g=>{g.moveTo(-60,-40);g.quadraticCurveTo(80,-90,210,-56);g.quadraticCurveTo(240,0,190,32);g.quadraticCurveTo(60,70,-50,50);g.quadraticCurveTo(-90,0,-60,-40)});c.restore()}
 c.restore()}
/* Igel im Blumentopf: Topfboden 0,0 */
function hog(t,o={}){const f=o.f||0;
 const N=17;P(c,'#5f8a3e',9,g=>{for(let i=0;i<=N*2;i++){const a=PI*.96+i/(N*2)*PI*1.08,r=i%2?178:228;const x=Math.cos(a)*r*.94,y=-250+sin(a)*r*1.12;i?g.lineTo(x,y):g.moveTo(x,y)}g.lineTo(150,-170);g.lineTo(-150,-170);g.closePath()});
 P(c,'#77a84e',0,g=>g.ellipse(0,-270,150,160,0,PI,0));for(let i=0;i<26;i++){const x=-130+rnd(i)*260,y=-420+rnd(i+30)*170;if(Math.hypot(x/160,(y+260)/180)<1)P(c,null,6,g=>{g.moveTo(x-9,y+14);g.lineTo(x,y-14);g.lineTo(x+9,y+14)})}
 if(f>0){c.save();c.translate(0,-258);c.scale(f,f);for(const i of[-1,1])ell(c,i*104,-66,32,32,'#c99463',8);P(c,'#f3d3a4',9,g=>{g.moveTo(-122,20);g.bezierCurveTo(-130,-110,-40,-100,0,-62);g.bezierCurveTo(40,-100,130,-110,122,20);g.bezierCurveTo(110,104,-110,104,-122,20)});
  for(const i of[-1,1]){ell(c,i*50,-18,31,34,'#fff',7);c.save();c.beginPath();c.ellipse(i*50,-18,29,32,0,0,7);c.clip();c.fillStyle=INK;c.beginPath();c.arc(i*50+(o.px||0)*12,-12,14,0,7);c.fill();c.fillStyle='#d9ae78';c.fillRect(i*50-40,-60,80,36);c.restore();P(c,null,8,g=>{g.moveTo(i*50-30,-24);g.lineTo(i*50+30,-24)});P(c,null,11,g=>{g.moveTo(i*50-28,-66);g.lineTo(i*50+28,-66)})}
  ell(c,0,22,24,18,INK,0);c.fillStyle='#fff';c.beginPath();c.arc(-7,16,5,0,7);c.fill();const m=o.m||0;if(m>.08)ell(c,0,58,20+m*14,5+m*18,'#7a1f3a',7);else P(c,null,8,g=>{g.moveTo(-26,58);g.lineTo(26,58)});c.restore()}
 c.save();c.translate(20,-500);c.rotate(.15);for(let i=0;i<6;i++){const a=i*PI/3;ell(c,Math.cos(a)*26,sin(a)*26,20,20,'#ff6fa8',6)}ell(c,0,0,16,16,'#ffd23f',6);c.restore();
 poly(c,[[-150,-180],[150,-180],[112,0],[-112,0]],'#d8693c',10);poly(c,[[-176,-216],[176,-216],[170,-158],[-170,-158]],'#ea8250',9)}
function stump(h){poly(c,[[-170,-h],[170,-h],[200,0],[-200,0]],'#8a5a3c',9);for(const x of[-90,0,80])P(c,null,6,g=>{g.moveTo(x,-h+50);g.quadraticCurveTo(x+14,-h*.5,x-6,-26)});ell(c,0,-h,172,38,'#e3b57c',8);ell(c,0,-h,104,22,null,5);ell(c,0,-h,46,10,null,5)}
/* Text im Stil der Untertitel und Etiketten */
const sub=(s,a,y=1440,fs=104)=>{if(a<=0)return;c.save();c.translate(540,y);const q=.85+.15*back(a);c.scale(q,q);c.globalAlpha=cl(a*2);c.font=fs+'px Comic';while(c.measureText(s).width>960)c.font=(--fs)+'px Comic';c.textAlign='center';c.textBaseline='middle';c.lineJoin='round';c.lineWidth=fs*.3;c.strokeStyle=INK;c.strokeText(s,3,5);c.fillStyle='#ffe94a';c.fillText(s,0,0);c.restore()};
const lbl=(ls,x,y,a,fs=62)=>{if(a<=0)return;c.save();c.translate(x,y);c.rotate(-.03);const q=back(a);c.scale(q,q);c.font=fs+'px Anton';c.textAlign='center';c.textBaseline='middle';c.lineJoin='round';ls.forEach((l,i)=>{const yy=(i-(ls.length-1)/2)*fs*1.14;c.lineWidth=17;c.strokeStyle='#000';c.strokeText(l,0,yy);c.fillStyle='#fff';c.fillText(l,0,yy)});c.restore()};
/* Park */
const RW=3000,RO=800;const park=(()=>{const q=createCanvas(RW,3000),g=q.getContext('2d');g.translate(0,RO);
 let s=g.createLinearGradient(0,-RO,0,800);s.addColorStop(0,'#3fb6e8');s.addColorStop(1,'#d6f5ff');g.fillStyle=s;g.fillRect(0,-RO,RW,1700);
 const cloud=(x,y,k)=>{const a=[[0,0,90],[90,-40,100],[190,0,84],[90,30,90]];for(const[lw,co]of[[16,INK],[0,'#fff']])a.forEach(([u,v,r])=>ell(g,x+u*k,y+v*k,r*k,r*k*.8,'#fff',lw))};cloud(300,-120,1.2);cloud(1250,-330,1);cloud(1900,-60,1.3);cloud(2500,-380,1.1);cloud(800,-560,1.1);
 P(g,'#8fd18a',8,z=>{z.moveTo(-50,900);z.lineTo(-50,560);z.bezierCurveTo(300,330,600,420,900,560);z.bezierCurveTo(1300,360,1700,380,2000,560);z.bezierCurveTo(2400,340,2800,420,3050,540);z.lineTo(3050,900);z.closePath()});
 const tree=(x,y,k,co)=>{g.save();g.translate(x,y);g.scale(k,k);poly(g,[[-34,0],[-24,-260],[24,-260],[34,0]],'#9a6440',9);const a=[[0,-460,150],[-120,-360,120],[120,-360,120],[-50,-300,110],[60,-300,110]];a.forEach(([u,v,r])=>ell(g,u,v,r,r,co,18));a.forEach(([u,v,r])=>ell(g,u,v,r,r,co,0));g.fillStyle='rgba(255,255,255,.22)';g.beginPath();g.ellipse(-50,-510,70,40,-.5,0,7);g.fill();g.restore()};
 tree(200,800,1.1,'#3f9e5a');tree(640,760,.75,'#58b45f');tree(1560,790,1.05,'#3f9e5a');tree(2050,765,.8,'#6cc065');tree(2600,800,1.15,'#3f9e5a');
 P(g,'#67bd5b',8,z=>{z.rect(-20,780,RW+40,1500)});g.fillStyle='#5aad50';for(let r=0;r<9;r++)if(r%2)g.fillRect(0,784+r*60,RW,60);
 P(g,'#f0d9a0',7,z=>{z.moveTo(-20,960);z.bezierCurveTo(800,900,2000,1010,3020,940);z.lineTo(3020,1110);z.bezierCurveTo(2000,1190,800,1080,-20,1140);z.closePath()});
 for(let i=0;i<70;i++){const x=rnd(i)*RW,y=rnd(i+99)>.5?830+rnd(i+7)*80:1190+rnd(i+7)*300;for(let k=0;k<5;k++){const a=k*1.257;ell(g,x+Math.cos(a)*11,y+sin(a)*11,8,8,['#fff','#ff8fc0','#ffd23f'][i%3],0)}ell(g,x,y,6,6,'#ff9a2e',0)}
 return q})();
function place(cam,f){c.fillStyle='#67bd5b';c.fillRect(0,0,W,H);inC(cam,()=>{const w=W/cam.z+40,h=H/cam.z+40,x=cl(cam.x-w/2,0,RW-w),y=Math.max(-RO,cam.y-h/2);c.drawImage(park,x,y+RO,w,h,x,y,w,h);f()})}
const C1=S.b1-.25,C2=S.p2-.35,C3=S.h1-.3,C4=S.r1-.7,C5=S.r2-.25,C6=S.p4-.45,C7=S.t1-.9,Q=S.q-.5;
const FX=860; // Finn
const bub=(t,ids,cuts,sets,...r)=>{let i=0;while(i<cuts.length&&t>=cuts[i])i++;bubble(sets[i],...r.slice(0,4),i?Math.min(A(t,cuts[i-1]),shown(t,ids,.6)):shown(t,ids,.6),r[4])};
function frame(t){c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;
 if(t<C1){ // Die Situation
  const cam={x:1010,y:530,z:key(t,[[0,1.1],[C1,1.2]],x=>x)};
  place(cam,()=>{const bx=1290+sin(t*2)*10,by=330+sin(t*3.2)*16;
   fig('finn',{t,x:FX,y:GY,bd:1,hd:.75,m:talk(t,['p1']),smile:.6,bup:.9,eye:1.12,px:.9,py:-.5,tilt:-.05,lean:.03,aL:[-196,-350],pL:book(PI+.12,.72),aR:[238,-566+sin(t*3)*6],pR:palm()});
   at(bx,by,.62,()=>bfly(t,{px:-.8,smile:.7}));
   lbl(['ME,','AN EXPERT'],FX+34,GY-318,A(t,-.3),66);lbl(['LITERALLY','A BUTTERFLY'],bx-10,by+215,A(t,-.3),60)});
  sub('Is this a pigeon?',A(t,-.2));
 }else if(t<C2){ // Schmetterling beleidigt
  burst('#ff5fa8','#ff86c0',t,.6);const m=talk(t,['b1']);at(540+sin(t*4)*10,1000+sin(t*6)*18,key(t,[[C1,1.5],[C1+.2,1.85],[C2,2]]),()=>bfly(t,{m,brow:-1,eye:1.1,sp:15,px:sin(t*3)*.3}));
  bub(t,'b1',[S.b1+1.0],[['EXCUSE ME?!'],['I was a CATERPILLAR','for this!']],540,330,540,800,{fs:80});
 }else if(t<C3){ // Kaktus
  const cam={x:1030,y:530,z:key(t,[[C2,1.1],[C3,1.2]],x=>x)};
  place(cam,()=>{at(1310,GY+6,1,()=>stump(330));at(1310,GY-322,.72,()=>hog(t,{}));
   fig('finn',{t,x:FX,y:GY,bd:1,hd:.75,m:talk(t,['p2']),smile:.8,bup:1,eye:1.12,px:.9,py:.1,tilt:.04,lean:.03,aL:[-196,-350],pL:book(PI+.12,.72),aR:[238,-520+sin(t*3)*6],pR:palm()});
   at(1060,150+sin(t*4)*14,.36,()=>bfly(t,{px:-.5,lid:.5,brow:-.6,arms:1}))});
  sub(t<S.p2+.85?'Okay, then …':'Is this a cactus?',t<S.p2+.85?shown(t,'p2',1):A(t,S.p2+.85));
 }else if(t<C4){ // Igel
  burst('#8fce4a','#a9e063',t,.3);at(540,1500,key(t,[[C3,1.55],[C3+.15,1.8],[C4,1.9]]),()=>hog(t,{f:back(A(t,C3+.1,.25)),m:talk(t,['h1'])}));
  bub(t,'h1',[S.h1+.62],[['Bro.'],['I have a FACE.']],540,290,400,800,{fs:100});
 }else if(t<C5){ // Rangerin: Buch verkehrt herum
  const cam={x:1030,y:530,z:key(t,[[C4,1.02],[S.r1+1.2,1.02],[C5,1.1]])},e=back(A(t,C4+.1,.35)),fl=ease(A(t,S.p3-.45,.4)),p3=t>S.p3-.1;let a,b;
  place(cam,()=>{b={t,x:lerp(1750,1260,e),y:GY+10,bd:-1,hd:-.75,m:talk(t,['r1']),brow:p3?0:.5,px:-.9,py:.3,lid:p3?.45:0,aL:[-190,-420+sin(t*14)*10*(p3?0:1)],aR:[130,-300]};
   a={t,x:800,y:GY+10,bd:1,hd:p3?.5:key(t,[[C4,.2],[S.r1+.2,.7]]),m:talk(t,['p3']),bup:p3?1.2:.4,eye:p3?1.25:1,pr:p3?12:17,px:.3,py:p3?0:.8,smile:p3?1:0,aL:[-60,-300],aR:[110,-300]};
   fig('rae',b);fig('finn',a);c.save();c.translate(a.x+20,GY+10-355);book(PI*(1-fl)+.04,1.02)();for(const[x,y]of[[-112,30],[110,34]])ell(c,x,y,27,25,ST.finn.skin,7);c.restore()});
  if(!p3)bub(t,'r1',[S.r1+.5],[['Sir …'],['your book is','UPSIDE DOWN.']],600,230,...top(cam,b,0,200),{fs:84});
  else bub(t,'p3',[S.p3+.5],[['OH!'],['That explains','SO MUCH!']],480,230,...top(cam,a,10,200),{fs:84});
 }else if(t<C7){ // Echte Taube landet auf dem Hut
  const L=C6-.35,u=ease(A(t,S.r2+.1,L-S.r2-.1)),land=t>L,hat=t>C6,cam={x:lerp(1030,960,ease(A(t,C6,.4))),y:lerp(420,400,ease(A(t,C6,.4))),z:key(t,[[C5,.96],[C6,.96],[C6+.35,1.12]])},sq=land?Math.max(0,1-A(t,L,.3)):0;let a,b;
  place(cam,()=>{b={t,x:1270,y:GY+10,bd:-1,hd:-.7,m:talk(t,['r2']),px:-.8,py:hat?-.3:-.9,bup:hat?0:.8,lid:hat?.5:0,smile:hat?-1:0,aL:hat?[-120,-280]:[-170,-690],aR:[130,-300]};
   a={t,x:850,y:GY+10,bd:1,hd:hat?.15:.5,sq:sq*.6,m:talk(t,['p4']),eye:1.15,bup:1,px:hat?0:.4,py:-1,smile:hat?1:0,aL:hat?[-200,-700]:[-130,-280],pL:hat?(()=>{c.save();c.scale(-1,1);palm(ST.finn.skin,-.6)();c.restore()}):null,aR:[130,-290]};
   fig('rae',b);if(!hat)point(b);fig('finn',a);
   const px=land?850:lerp(1700,850,u),py=land?GY+10-872+sq*40:lerp(-420,GY+10-872,u*u);
   at(px,py,.5,()=>{pigeon(t,{hd:-1,px:hat?.2:.3,py:hat?.6:0,lid:hat?.4:0});if(!land)for(const i of[-1,1]){c.save();c.translate(0,-280);c.scale(1,sin(t*38)*i>0?1:-.6);P(c,'#7d88aa',10,g=>{g.moveTo(i*20,-50);g.quadraticCurveTo(i*150,-210,i*400,-230);g.lineTo(i*350,-160);g.lineTo(i*370,-130);g.lineTo(i*300,-90);g.lineTo(i*310,-50);g.quadraticCurveTo(i*150,40,i*20,60);g.closePath()});c.restore()}})});
  if(!hat)bub(t,'r2',[S.r2+.75],[['Look UP!'],['THAT is a PIGEON!']],540,1480,...(p=>[p[0],p[1]])(pr(cam,1240,GY-490)),{fs:88});
  else sub('Is this a hat?',shown(t,'p4',.9));
 }else{ // Tauben-Gremium betrachtet den Menschen
  const T=Math.min(t,Q),cam={x:1055,y:520,z:key(T,[[C7,1.25],[C7+.9,1.06],[Q,1.1]])},fz=A(t,Q,.3);
  place(cam,()=>{at(1420,760,.62,()=>{fig('finn',{t,x:0,y:0,bd:-1,hd:-.3,smile:1,eye:1.1,px:sin(t*1.5)*.6,py:-.2,aL:[-150,-330],pL:book(.2,.7),aR:[150+sin(t*9)*26,-740]})});
   // Ast
   P(c,'#8a5a3c',11,g=>{g.moveTo(400,930);g.quadraticCurveTo(1000,880,1700,960);g.lineTo(1700,1040);g.quadraticCurveTo(1000,980,400,1030);g.closePath()});for(const[x,y,r]of[[1560,930,-.5],[1180,1010,2.3],[520,1040,2.6]])at(x,y,1,()=>P(c,'#58b45f',8,g=>{g.moveTo(0,0);g.quadraticCurveTo(50,-60,120,0);g.quadraticCurveTo(50,50,0,0)}),r);
   at(630,930,.62,()=>pigeon(T+1,{hd:1,lid:.45,top:1,px:.6}));
   at(930,922,1,()=>pigeon(T,{hd:1,m:talk(T,['t1']),mono:1,bow:1,px:.8,wing:1,wa:-.14+sin(T*3)*.03}));
   at(1270,790+sin(t*5)*10,.44,()=>bfly(t,{m:talk(T,['b2']),lid:.55,brow:-.7,px:.5,sp:6}));
   lbl(['PIGEONS'],930,745,t<Q?A(t,C7+.3):0,80);lbl(['HUMANS'],1400,590,t<Q?A(t,C7+.5):0,72)});
  if(t<Q){if(t<S.b2-.1)sub('Is this intelligent life?',shown(t,'t1',.5));else bubble(['Not even CLOSE.'],560,1450,...pr(cam,1270,890),shown(t,'b2',.7),{fs:92})}
  if(t>Q){c.fillStyle=`rgba(255,255,255,${(1-fz)*.9})`;c.fillRect(0,0,W,H);const b=back(fz)*26;c.strokeStyle='#fff';c.lineWidth=b*2;c.strokeRect(0,0,W,H);c.strokeStyle=INK;c.lineWidth=8;c.strokeRect(b,b,W-2*b,H-2*b);const q=S.q;
   sfx('WHICH MEME',540,200,-.04,A(t,q,.25),150,'#fff');sfx('IS THIS?',540,360,-.04,A(t,q+.2,.25),150,'#ffd23f');sfx('TELL ME IN THE',540,1420,-.03,A(t,q+1.1,.25),108,'#fff');sfx('COMMENTS!',540,1558+sin(t*9)*6,-.03,A(t,q+1.25,.25),146,'#ffd23f')}
 }
 for(const s of [C1,C2,C3,C4,C5,C7])if(t>=s&&t<s+.1){c.fillStyle=`rgba(255,255,255,${.75*(1-(t-s)/.1)})`;c.fillRect(0,0,W,H)}
}
function point(o){c.save();c.translate(o.x,o.y);const[x,y]=o.aL;limb(c,[x,y-8],[x-6,y-40],[x-14,y-70],20,ST.rae.skin);c.restore()}

const {createCanvas,GlobalFonts}=require(require('path').join(process.env.MEME_HOME,'node_modules/@napi-rs/canvas'));
const fs=require('fs');const G='/usr/share/fonts/truetype/google-fonts/ofl/';
GlobalFonts.registerFromPath(G+'anton/Anton-Regular.ttf','Anton');GlobalFonts.registerFromPath(G+'comicrelief/ComicRelief-Bold.ttf','Comic');
const {S,D,env,END}=JSON.parse(fs.readFileSync(process.env.EP+'/time.json'));
const W=1080,H=1920,INK='#1b1430';const cv=createCanvas(W,H);const c=cv.getContext('2d');
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,t)=>a+(b-a)*t,sin=Math.sin,PI=Math.PI;
const ease=x=>{x=cl(x);return x*x*(3-2*x)};const back=x=>{x=cl(x);const s=1.9;return 1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2)};
const key=(t,k,e=ease)=>{if(t<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(t<k[i][0])return lerp(k[i-1][1],k[i][1],e((t-k[i-1][0])/(k[i][0]-k[i-1][0])));return k[k.length-1][1]};
const talk=(t,ids)=>{for(const i of ids){const d=t-S[i];if(d>=0&&d<D[i])return Math.max(.12,(env[i][Math.floor(d*30)]||0))}return 0};
const rnd=n=>{const x=sin(n*127.1)*43758.5453;return x-Math.floor(x)};
function P(g,fill,lw=8,path){g.beginPath();path(g);if(fill){g.fillStyle=fill;g.fill()}if(lw){g.lineWidth=lw;g.strokeStyle=INK;g.lineJoin=g.lineCap='round';g.stroke()}}
const ell=(g,x,y,rx,ry,f,lw=8,r=0)=>P(g,f,lw,g=>g.ellipse(x,y,Math.max(.1,rx),Math.max(.1,ry),r,0,2*PI));
const poly=(g,pts,f,lw=8,close=true)=>P(g,f,lw,g=>{pts.forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));if(close)g.closePath()});
function limb(g,a,m,b,w,col){for(const [ww,cc] of [[w+15,INK],[w,col]]){g.beginPath();g.moveTo(...a);g.quadraticCurveTo(...m,...b);g.lineWidth=ww;g.strokeStyle=cc;g.lineCap='round';g.stroke()}}
/* ---------- Hintergrund ---------- */
const BW=3000,BH=2500,OY=450,bg=createCanvas(BW,BH);{const g=bg.getContext('2d');g.translate(0,OY);
 let q=g.createLinearGradient(0,0,0,1000);q.addColorStop(0,'#ff9e6d');q.addColorStop(.6,'#ffd98a');q.addColorStop(1,'#fff0c4');g.fillStyle=q;g.fillRect(0,-OY,BW,BH);
 g.fillStyle='rgba(255,255,255,.35)';for(let y=-442;y<900;y+=26)for(let x=(Math.abs(y/26)%2)*13;x<BW;x+=26){const r=7*(1-Math.max(0,y)/900);if(r>1){g.beginPath();g.arc(x,y,r,0,7);g.fill()}}
 ell(g,2300,330,130,130,'#fff3b0',0);
 const cols=['#4aa3a2','#e8637a','#6c6fc9','#f2a23a','#58b27a','#c96aa8','#4c8fd0','#e57f4f'];let x=-60;
 for(let i=0;i<8;i++){const w=370+rnd(i)*60,h=560+rnd(i+9)*260,y=1130-h;
  poly(g,[[x,y],[x+w,y],[x+w,1140],[x,1140]],cols[i],7);
  if(i%2)poly(g,[[x-14,y],[x+w/2,y-150],[x+w+14,y]],'#7a3550',7);else poly(g,[[x-10,y-34],[x+w+10,y-34],[x+w+10,y],[x-10,y]],'#fff1d6',7);
  for(let r=0;r<Math.floor((h-300)/150)+1;r++)for(let k=0;k<3;k++){const wx=x+40+k*(w-60)/3,wy=y+40+r*150;poly(g,[[wx,wy],[wx+72,wy],[wx+72,wy+96],[wx,wy+96]],'#ffe9a8',6);g.fillStyle='rgba(27,20,48,.18)';g.fillRect(wx+36,wy+3,33,90);poly(g,[[wx-8,wy+96],[wx+80,wy+96],[wx+80,wy+110],[wx-8,wy+110]],'#fff',5)}
  poly(g,[[x+30,930],[x+w-30,930],[x+w-30,1130],[x+30,1130]],'#33405f',6);g.fillStyle='rgba(255,255,255,.18)';g.beginPath();g.moveTo(x+60,1125);g.lineTo(x+170,935);g.lineTo(x+230,935);g.lineTo(x+120,1125);g.fill();
  const n=6,sw=(w-20)/n;for(let k=0;k<n;k++)P(g,k%2?'#fff':cols[(i+3)%8],6,g=>{g.moveTo(x+10+k*sw,870);g.lineTo(x+10+(k+1)*sw,870);g.lineTo(x+10+(k+1)*sw,930);g.arc(x+10+(k+.5)*sw,930,sw/2,0,PI);g.closePath()});
  x+=w}
 g.fillStyle='#d9b38c';g.fillRect(0,1130,BW,1000);g.strokeStyle='rgba(27,20,48,.22)';g.lineWidth=5;
 for(let r=0;r<10;r++){const y=1130+r*r*9+r*26;g.beginPath();g.moveTo(0,y);g.lineTo(BW,y);g.stroke()}
 for(let i=-10;i<40;i++){g.beginPath();g.moveTo(BW/2+(i-15)*110,1130);g.lineTo(BW/2+(i-15)*(110+120*920/370),2050);g.stroke()}
 g.lineWidth=7;g.strokeStyle=INK;g.beginPath();g.moveTo(0,1130);g.lineTo(BW,1130);g.stroke();
}
const bgBlur=createCanvas(BW,BH);{const g=bgBlur.getContext('2d');g.filter='blur(9px)';g.drawImage(bg,0,0)}
function street(cam,blur){const p=.8,z=lerp(1,cam.z,.75);c.save();c.translate(W/2,H/2);c.scale(z,z);c.translate(-(cam.x-960)*p-BW/2,-(cam.y-540)*p-820-OY);c.imageSmoothingEnabled=true;c.imageSmoothingQuality='high';c.drawImage(blur?bgBlur:bg,0,0,BW,BH);c.restore()}
function burst(a,b,t,sp=.25){c.fillStyle=a;c.fillRect(0,0,W,H);c.fillStyle=b;const n=22;for(let i=0;i<n;i++){const u=i/n*2*PI+t*sp;c.beginPath();c.moveTo(W/2,H/2+60);c.lineTo(W/2+1500*Math.cos(u),H/2+1500*sin(u));c.lineTo(W/2+1500*Math.cos(u+PI/n),H/2+1500*sin(u+PI/n));c.fill()}
 c.fillStyle='rgba(27,20,48,.10)';for(let y=0;y<H;y+=30)for(let x=(y/30%2)*15;x<W;x+=30){const d=Math.hypot(x-W/2,y-H/2)/1100,r=13*(d-.35);if(r>1){c.beginPath();c.arc(x,y,r,0,7);c.fill()}}}
/* ---------- Figuren ---------- Füße bei y=0, Kopfmitte y=-660 */
const HY=-655;
const ST={ich:{skin:'#f6c39b',top:'#2f9e6b',top2:'#23805a',leg:'#33405f',shoe:'#fff',R:140,lab:['']},
 st:{skin:'#e9b08a',top:'#7a4fa3',top2:'#613c86',leg:'#2b2440',shoe:'#d43d5e',R:134,lab:['']},
 ka:{skin:'#c98a5e',top:'#ffc928',top2:'#e6a90c',leg:'#1fa3b5',shoe:'#ff5b8a',R:134,lab:['']},
 mi:{skin:'#ffd9c0',top:'#6fa8f5',top2:'#4f88d8',leg:'#6fa8f5',shoe:'#ffb3d1',R:138,lab:['']}};
function fig(n,o){const s=ST[n],R=s.R,t=o.t;const w=o.walk||0,ph=o.ph||0,bd=o.bd??1,hd=o.hd??bd,bob=-Math.abs(sin(ph))*16*w+sin(t*2.6+R)*3;
 c.save();c.translate(o.x,o.y);const k=o.s||1;c.scale(k,k);
 c.fillStyle='rgba(27,20,48,.25)';c.beginPath();c.ellipse(0,4,170,24,0,0,7);c.fill();
 const sit=o.sit?140:0,sq=o.sq||0;c.scale(1+sq*.12,1-sq*.14);
 // Beine
 for(const i of [1,-1]){const sw=sin(ph)*i*w,fx=i*42*(1-.4*w)+sw*85*bd,fy=-18-Math.max(0,Math.cos(ph)*i*w)*46;limb(c,[i*36,-300+bob+sit],sit?[i*110,-215]:[i*42+sw*52*bd+14*bd,-160],[fx,fy-14],n=='mi'?58:44,s.leg);
  P(c,s.shoe,7,g=>{g.ellipse(fx+20*bd,fy,54,27,0,PI,2*PI);g.lineTo(fx+20*bd+54,fy+14);g.lineTo(fx+20*bd-54,fy+14);g.closePath()})}
 c.translate(0,bob+sit);c.rotate(o.lean||0);
 const sh=o.shrug||0,A=(side,h,col)=>{const a=[side*82,-478-sh*26],m=[(a[0]+h[0])/2+side*46,(a[1]+h[1])/2+46];limb(c,a,m,h,42,col);ell(c,h[0],h[1],27,25,s.skin,7)};
 const L=o.aL||[-120,-270],Rr=o.aR||[120,-270];
 if(n=='ka'){const u=sin(t*5)*30;c.beginPath();c.moveTo(-bd*60,-320);c.bezierCurveTo(-bd*200,-300,-bd*150+u,-480,-bd*230+u,-520);c.lineWidth=40;c.strokeStyle=INK;c.stroke();c.lineWidth=25;c.strokeStyle='#ff8a3c';c.stroke()}
 A(-bd,bd>0?L:Rr,s.top2);
 // Haare hinten
 const hx=o.hx||0,hy=HY+(o.hy||0),fx=hd*R*.34;
 const hair=(p,f)=>{c.save();c.translate(hx,hy);c.rotate(o.tilt||0);P(c,f,8,p);c.restore()};
 if(n=='ka')hair(g=>{g.moveTo(-R*1.12,R*.75);g.bezierCurveTo(-R*1.5,-R*1.5,R*1.5,-R*1.5,R*1.12,R*.75);g.quadraticCurveTo(0,R*1.05,-R*1.12,R*.75)},'#2ab7a9');
 if(n=='st'){hair(g=>g.ellipse(-hd*R*.25,-R*1.3,58,54,0,0,7),'#3b2338');c.save();c.translate(hx,hy);c.rotate(-.5);poly(c,[[-90,-R*1.32],[95,-R*1.32],[118,-R*1.27],[95,-R*1.2],[-90,-R*1.2]],'#ffcf3f',6);c.restore();hair(g=>g.ellipse(0,-8,R*1.09,R*1.08,0,0,7),'#3b2338')}
 if(n=='mi')hair(g=>{g.moveTo(-R*1.05,-R*.3);g.bezierCurveTo(-R*1.3,-R*1.6,R*1.3,-R*1.6,R*1.05,-R*.3);g.bezierCurveTo(R*1.5,R,R*1.1,R*2.2,R*.9,R*2.5);g.quadraticCurveTo(0,R*2,-R*.9,R*2.5);g.bezierCurveTo(-R*1.1,R*2.2,-R*1.5,R,-R*1.05,-R*.3)},'#b79cf0');
 if(s.back)c.save(),c.translate(hx,hy),c.rotate(o.tilt||0),s.back(R,hd,fx,o),c.restore();
 // Hals+Rumpf
 limb(c,[0,-500],[hx*.4,-530],[hx*.75,hy+R*.7],40,s.skin);
 P(c,s.top,8,g=>{const y=-515-sh*22;g.moveTo(-60,y);g.quadraticCurveTo(-112,y+8,-108,-430);g.lineTo(n=='st'||n=='ka'?-84:-98,-360);g.lineTo(-104,-272);g.quadraticCurveTo(0,-250,104,-272);g.lineTo(n=='st'||n=='ka'?84:98,-360);g.lineTo(108,-430);g.quadraticCurveTo(112,y+8,60,y);g.quadraticCurveTo(0,y+34,-60,y)});
 if(n=='ich'){P(c,null,6,g=>{g.moveTo(-20,-492);g.lineTo(-22,-440);g.moveTo(20,-492);g.lineTo(22,-440)});}
 if(n=='st')poly(c,[[-34,-505],[0,-425],[34,-505]],'#fff',6);
 if(n=='mi'){c.fillStyle='#fff6b8';for(const [a,b] of [[-60,-450],[58,-440],[-55,-300],[60,-305]]){c.beginPath();c.arc(a,b,13,.6,5);c.quadraticCurveTo(a+2,b,a+11,b+7);c.fill()}}
 if(s.torso)s.torso(o,bd);
 // Kopf
 c.save();c.translate(hx,hy);c.rotate(o.tilt||0);
 if(n=='ich'||s.m)ell(c,-hd*R*.92,18,26,34,s.skin,7);
 P(c,s.skin,8,g=>{g.moveTo(-R,-10);g.bezierCurveTo(-R,-R*1.32,R,-R*1.32,R,-10);g.bezierCurveTo(R*.98,R*.75,R*.45,R*1.02,hd*R*.12,R*1.02);g.bezierCurveTo(-R*.45,R*1.02,-R*.98,R*.75,-R,-10)});
 if(n=='ich'){c.fillStyle='rgba(170,90,50,.45)';for(let i=0;i<16;i++){c.beginPath();c.arc(fx+(rnd(i)-.5)*150,R*(.62+rnd(i+40)*.28),3.4,0,7);c.fill()}}
 if(o.blush){c.fillStyle=`rgba(255,80,90,${.5*o.blush})`;for(const i of [-1,1]){c.beginPath();c.ellipse(fx+i*74,38,28,17,0,0,7);c.fill()}}
 if(o.red){c.save();c.globalAlpha=o.red*.4;c.fillStyle='#ff2020';c.beginPath();c.ellipse(0,-10,R*.96,R*.97,0,0,7);c.fill();c.restore()}
 // Augen
 const eo=o.eye??1,blink=(o.noblink?0:((t*1+R*.37)%3.1<.11?1:0));
 for(const i of [-1,1]){const far=(i*hd>0)?1-.28*Math.abs(hd):1,ex=fx+i*R*.36,ey=-22,rx=37*far*(1+.12*(eo-1)),ry=Math.max(3,(blink?4:46*eo));
  ell(c,ex,ey,rx,ry,'#fff',7);
  if(!blink){c.save();c.beginPath();c.ellipse(ex,ey,rx-3,ry-3,0,0,7);c.clip();const px=ex+(o.px??hd*.5)*16,py=ey+(o.py||0)*20;
   if(o.dizzy){c.lineWidth=6;c.strokeStyle=INK;c.beginPath();for(let q=0;q<44;q++){const u=q*.36+t*9,r=q*.8;c.lineTo(ex+Math.cos(u)*r,ey+sin(u)*r)}c.stroke()}
   else if(o.heart){c.fillStyle='#ff2f5e';const r=(25+4*sin(t*14));c.beginPath();c.moveTo(px,py+r);c.bezierCurveTo(px-r*1.7,py-r*.1,px-r*.8,py-r*1.2,px,py-r*.35);c.bezierCurveTo(px+r*.8,py-r*1.2,px+r*1.7,py-r*.1,px,py+r);c.fill()}
   else{const pr=o.pr??17;c.fillStyle=INK;c.beginPath();c.arc(px,py,pr,0,7);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(px+5,py-6,pr*.34,0,7);c.fill()}
   c.restore()}
  if(o.lid){c.save();c.beginPath();c.ellipse(ex,ey,rx,ry,0,0,7);c.clip();c.fillStyle=s.skin;c.fillRect(ex-60,ey-80,120,80-46+92*o.lid);c.restore();P(c,null,7,g=>{const y=ey-46+92*o.lid;g.moveTo(ex-rx,y);g.lineTo(ex+rx,y)})}
  if(n!='ich'&&!s.m)P(c,null,7,g=>{g.moveTo(ex+i*rx*.75,ey-ry*.6);g.lineTo(ex+i*(rx+15),ey-ry*.6-15)});
  const br=o.brow||0,by=ey-Math.max(46,46*eo)-22-(o.bup||0)*20;P(c,null,14,g=>{g.moveTo(ex-i*32*far,by+br*20);g.lineTo(ex+i*32*far,by-br*18)})}
 if(n=='st'){for(const i of [-1,1])P(c,'rgba(190,225,255,.18)',9,g=>g.ellipse(fx+i*R*.38,-20,R*.35,R*.4,0,0,7));P(c,null,9,g=>{g.moveTo(-hd*R*.95,-26);g.lineTo(fx-hd*R*.72,-26)})}
 P(c,s.skin,7,g=>{g.moveTo(fx+hd*8,10);g.quadraticCurveTo(fx+hd*46,38,fx+hd*6,44)});
 // Mund
 const m=o.m||0,mx=fx+hd*4,my=R*.62;
 if(o.whis)ell(c,mx+hd*10,my-6,15,17,'#7a1f3a',7);
 else if(m>.08){const mw=lerp(30,54,m)*(o.mw||1),mh=8+44*m;c.save();c.beginPath();c.ellipse(mx,my,mw,mh,0,0,7);c.fillStyle='#7a1f3a';c.fill();c.clip();c.fillStyle='#ff7c8c';c.beginPath();c.ellipse(mx,my+mh*.85,mw*.7,mh*.55,0,0,7);c.fill();c.fillStyle='#fff';c.fillRect(mx-mw,my-mh-2,mw*2,mh*.42);c.restore();ell(c,mx,my,mw,mh,null,7)}
 else P(c,null,8,g=>{const u=o.smile||0;g.moveTo(mx-38,my-u*13);g.quadraticCurveTo(mx,my+u*24,mx+38,my-u*13)});
 // Haare vorn
 if(n=='ich')P(c,'#d9622b',8,g=>{const q=[[-1.06,-.05],[-1.2,-.5],[-.98,-.62],[-1.05,-1.12],[-.6,-1.02],[-.38,-1.48],[-.05,-1.1],[.35,-1.5],[.52,-1.05],[1.02,-1.15],[.96,-.62],[1.2,-.5],[1.05,-.05],[.86,-.5],[.45,-.66],[.2,-.5],[-.1,-.7],[-.45,-.52],[-.84,-.52]];q.forEach((p,i)=>i?g.lineTo(p[0]*R,p[1]*R):g.moveTo(p[0]*R,p[1]*R));g.closePath()});
 if(n=='st')P(c,'#3b2338',8,g=>{g.moveTo(-R*1.05,0);g.bezierCurveTo(-R*1.1,-R*1.4,R*1.1,-R*1.4,R*1.05,0);g.quadraticCurveTo(R*.8,-R*.62,hd*R*.1,-R*.78);g.quadraticCurveTo(-R*.8,-R*.62,-R*1.05,0)});
 if(n=='ka'){const wg=(o.wig||0)*sin(t*30)*.18;for(const i of [-1,1]){c.save();c.translate(i*R*.62,-R*.95);c.rotate(i*.32+wg);poly(c,[[-46,24],[0,-82],[46,24]],'#ff8a3c',8);poly(c,[[-22,14],[0,-46],[22,14]],'#ffd0dd',0);c.restore()}
  P(c,'#2ab7a9',8,g=>{g.moveTo(-R*1.08,R*.3);g.bezierCurveTo(-R*1.2,-R*1.35,R*1.2,-R*1.35,R*1.08,R*.3);g.quadraticCurveTo(R*.92,-R*.3,R*.8,-R*.52);g.lineTo(-R*.8,-R*.52);g.quadraticCurveTo(-R*.92,-R*.3,-R*1.08,R*.3)})}
 if(n=='mi'){P(c,'#b79cf0',8,g=>{g.moveTo(-R*1.06,R*.2);g.bezierCurveTo(-R*1.15,-R*1.4,R*1.15,-R*1.4,R*1.06,R*.2);g.quadraticCurveTo(R*.8,-R*.6,0,-R*.62);g.quadraticCurveTo(-R*.8,-R*.6,-R*1.06,R*.2)});P(c,'#ff7fb0',7,g=>g.roundRect(-R*.86+fx*.4,-R*1.02,R*1.72,58,28));c.lineWidth=6;c.strokeStyle='#fff';for(const i of [-1,1]){c.beginPath();c.arc(fx*.4+i*52,-R*.86,18,.3,PI-.3);c.stroke()}}
 if(s.front)s.front(R,hd,fx,o);
 if(o.sweat)for(let i=0;i<4;i++){const u=(t*1.3+i*.25)%1;const a=(i%2?1:-1);c.save();c.globalAlpha=(1-u)*o.sweat;P(c,'#7fd6ff',5,g=>{const x=a*(R+18+u*62),y=-60-sin(u*PI)*60+u*60+i*14;g.moveTo(x,y-22);g.quadraticCurveTo(x+17,y+8,x,y+13);g.quadraticCurveTo(x-17,y+8,x,y-22)});c.restore()}
 if(o.vein){c.save();c.translate(-hd*R*.6,-R*.66);c.scale(1+.2*sin(t*18),1+.2*sin(t*18));c.strokeStyle='#e01b3c';c.lineWidth=9;for(let i=0;i<4;i++){c.rotate(PI/2);c.beginPath();c.moveTo(8,24);c.quadraticCurveTo(8,8,24,8);c.stroke()}c.restore()}
 c.restore();
 // Requisiten
 const pr=o.prop;const h=bd>0?Rr:L;
 if(pr=='papers'){c.save();c.translate(h[0],h[1]);c.rotate(-.12*bd);for(let i=5;i>=0;i--)poly(c,[[-62+i*3,-96-i*5],[52+i*3,-96-i*5],[52+i*3,52-i*4],[-62+i*3,52-i*4]],i?'#e9e4d6':'#fff',5);c.fillStyle='#d43d5e';c.font='34px Anton';c.textAlign='center';c.textBaseline='middle';c.fillText('2025',-5,-60);c.fillStyle='#8a86a0';for(let i=0;i<4;i++)c.fillRect(-46,-32+i*20,84-(i%2)*22,7);c.restore()}
 if(pr=='phone'){c.save();c.translate(h[0]+8*bd,h[1]-34);c.rotate(.15*bd);P(c,'#ff5b8a',7,g=>g.roundRect(-36,-62,72,124,13));P(c,'#d8fbff',0,g=>g.roundRect(-26,-48,52,94,6));poly(c,[[-12,-22],[18,0],[-12,22]],'#ff2f5e',0);c.restore()}
 if(pr=='cup'){c.save();c.translate(h[0],h[1]-30);poly(c,[[-30,-46],[30,-46],[22,46],[-22,46]],'#fff',7);poly(c,[[-27,-16],[27,-16],[24,18],[-24,18]],'#a5673f',6);poly(c,[[-36,-60],[36,-60],[34,-44],[-34,-44]],INK,5);c.restore()}
 if(pr=='pillow'){c.save();c.translate(h[0]+10*bd,h[1]+6);c.rotate(.25);P(c,'#fff',8,g=>{g.moveTo(-88,-60);g.quadraticCurveTo(0,-40,88,-60);g.quadraticCurveTo(68,0,88,60);g.quadraticCurveTo(0,42,-88,60);g.quadraticCurveTo(-68,0,-88,-60)});c.restore()}
 A(bd,h,s.top);
 for(const [f,p] of [[o.pL,L],[o.pR,Rr]])if(f){c.save();c.translate(p[0],p[1]);f();c.restore();ell(c,p[0],p[1],22,20,s.skin,6)}
 // Label
 if(o.lab!==0){const q=o.lab??1;c.save();c.translate(0,-378);c.scale(q,q);c.rotate(-.05);c.textAlign='center';c.textBaseline='middle';const fs=s.lab.length==1?104:58;c.font=fs+'px Anton';c.lineJoin='round';s.lab.forEach((l,i)=>{const y=(i-(s.lab.length-1)/2)*fs*1.12;c.lineWidth=17;c.strokeStyle='#000';c.strokeText(l,0,y);c.fillStyle='#fff';c.fillText(l,0,y)});c.restore()}
 c.restore()}
/* ---------- Text ---------- */
function bubble(lines,x,y,tx,ty,a,o={}){if(a<=0)return;c.save();c.translate(x,y);const q=back(a);c.scale(q,q);c.font=(o.fs||60)+'px Comic';c.textAlign='center';c.textBaseline='middle';const fs=o.fs||60,w=Math.max(...lines.map(l=>c.measureText(l).width))/2+58,h=lines.length*fs*.6+42;tx-=x;ty-=y;
 const path=g=>{if(o.spiky){const n=26;for(let i=0;i<n*2;i++){const u=i/(n*2)*2*PI,r=i%2?1.05:1.3+.09*rnd(i);const X=Math.cos(u)*w*r,Y=sin(u)*h*r*1.08;i?g.lineTo(X,Y):g.moveTo(X,Y)}g.closePath()}else g.roundRect(-w,-h,w*2,h*2,Math.min(h,62))};
 const nx=30,sx=cl(tx*.4,-w*.6,w*.6),sy=Math.sign(ty)*h*.6;const tail=g=>{g.moveTo(sx+Math.abs(nx)+18,sy);g.lineTo(tx,ty);g.lineTo(sx-Math.abs(nx)-18,sy);g.closePath()};
 P(c,'#fff',18,path);P(c,'#fff',18,tail);P(c,'#fff',0,path);P(c,'#fff',0,tail);
 c.fillStyle=INK;lines.forEach((l,i)=>c.fillText(l,0,(i-(lines.length-1)/2)*fs*1.18+3));c.restore()}
function sfx(txt,x,y,r,a,fs,col){if(a<=0)return;c.save();c.translate(x,y);c.rotate(r);const q=back(a);c.scale(q,q);c.font=fs+'px Anton';c.textAlign='center';c.textBaseline='middle';c.lineJoin='round';c.lineWidth=fs*.26;c.strokeStyle=INK;c.strokeText(txt,5,6);c.fillStyle=col;c.fillText(txt,0,0);c.restore()}
const note=(x,y,s,a)=>{c.save();c.globalAlpha=cl(a);c.translate(x,y);c.scale(s,s);ell(c,0,0,20,15,INK,0,-.4);c.lineWidth=8;c.strokeStyle=INK;c.beginPath();c.moveTo(17,-4);c.lineTo(17,-72);c.quadraticCurveTo(44,-60,40,-34);c.stroke();c.restore()};
/* ---------- Kamera, Zeit-Helfer ---------- */
const pr=(cam,x,y)=>[(x-cam.x)*cam.z+W/2,(y-cam.y)*cam.z+H/2];
const inC=(cam,f)=>{c.save();c.translate(W/2,H/2);c.scale(cam.z,cam.z);c.translate(-cam.x,-cam.y);f();c.restore()};
const A=(t,s,d=.22)=>cl((t-s)/d);const shown=(t,id,ex=.28)=>t<S[id]+D[id]+ex?A(t,S[id]-.05):0;
const GY=1035;
const top=(cam,o,dx=0,up=175)=>{const k=o.s||1;return pr(cam,o.x+((o.hx||0)+dx)*k,o.y+(HY+(o.hy||0)-up)*k)};
/* ---------- Tiere und Requisiten (mit at(x,y,s,fn) platzieren) ---------- */
const head=(n,x,y,s,o)=>{c.save();c.translate(x,y);c.scale(s,s);c.translate(0,655);fig(n,{t:1,x:0,y:0,lab:0,noblink:1,bd:1,...o});c.restore()};
const at=(x,y,s,f,r=0)=>{c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);f();c.restore()};
function cat(){ // schreiende Katze
 limb(c,[0,120],[0,200],[0,330],230,'#8f8aa8');
 for(const i of[-1,1]){poly(c,[[i*50,-105],[i*128,-190],[i*140,-30]],'#8f8aa8',9);poly(c,[[i*78,-100],[i*118,-148],[i*122,-62]],'#ffb3c7',0)}
 ell(c,0,0,150,138,'#a7a2c0',9);for(const i of[-1,0,1])poly(c,[[i*34-9,-132],[i*34+9,-132],[i*30,-84]],'#6f6a8c',0);
 for(const i of[-1,1]){ell(c,i*62,-38,44,48,'#fff',8);c.fillStyle=INK;c.beginPath();c.arc(i*62,-38,11,0,7);c.fill();for(const k of[-1,0,1])P(c,null,6,g=>{g.moveTo(i*108,34+k*16);g.lineTo(i*186,28+k*30)})}
 poly(c,[[-14,8],[14,8],[0,24]],'#ff7c9c',6);
 P(c,'#7a1f3a',9,g=>g.ellipse(0,76,62,50,0,0,7));ell(c,0,104,36,20,'#ff7c8c',0);poly(c,[[-44,44],[-26,42],[-34,72]],'#fff',5);poly(c,[[44,44],[26,42],[34,72]],'#fff',5)}
function dog(){ // cooler Hund mit Pixelbrille
 limb(c,[0,120],[0,200],[0,330],210,'#8a5a3c');
 ell(c,0,0,138,140,'#a8714d',9);for(const i of[-1,1])P(c,'#6b4029',9,g=>{g.moveTo(i*84,-122);g.bezierCurveTo(i*200,-140,i*210,60,i*150,84);g.bezierCurveTo(i*110,70,i*118,-30,i*84,-122)});
 ell(c,0,62,82,62,'#f3dcc0',8);ell(c,0,30,32,23,INK,0);P(c,null,8,g=>{g.moveTo(0,52);g.lineTo(0,74);g.quadraticCurveTo(30,104,58,72)});
 c.fillStyle='#000';const u=17;for(const [x,y,w,hh] of[[-9,-4,18,1.4],[-7,-3,6,2],[-6,-1,4,1.2],[1,-3,6,2],[2,-1,4,1.2]])c.fillRect(x*u,y*u-6,w*u,hh*u);c.fillStyle='#fff';for(const x of[-6,2]){c.fillRect(x*u,-3*u,u,u);c.fillRect((x+1)*u,-2*u,u,u)}}
function goose(){ // skeptische Gans
 limb(c,[-6,40],[-30,200],[-20,360],120,'#fff');ell(c,0,-10,118,112,'#fff',9);
 for(const i of[-1,1]){const x=i*44+14;ell(c,x,-40,38,40,'#fff',8);c.fillStyle=INK;c.beginPath();c.arc(x+18,-34,14,0,7);c.fill();c.save();c.beginPath();c.ellipse(x,-40,38,40,0,0,7);c.clip();c.fillStyle='#d9e6f2';c.fillRect(x-50,-90,100,i<0?46:28);c.restore();P(c,null,8,g=>{const y=i<0?-44:-62;g.moveTo(x-36,y);g.lineTo(x+36,y)})}
 P(c,'#ff9a2e',9,g=>{g.moveTo(-30,16);g.quadraticCurveTo(60,-2,142,38);g.quadraticCurveTo(60,76,-30,58);g.closePath()});P(c,null,7,g=>{g.moveTo(-22,38);g.quadraticCurveTo(60,30,136,38)})}


function boom(){ // Kopf explodiert
 limb(c,[0,120],[0,200],[0,330],110,'#f1b98d');P(c,'#e8432e',9,g=>{g.moveTo(-190,340);g.quadraticCurveTo(-170,190,-40,178);g.lineTo(40,178);g.quadraticCurveTo(170,190,190,340);g.closePath()});
 const puff=(a,col,lw)=>a.forEach(([x,y,r])=>ell(c,x,y,r,r,col,lw));
 const A=[[0,-120,72],[-70,-168,62],[70,-168,62],[-118,-226,58],[118,-226,58],[-52,-262,72],[52,-262,72],[0,-215,80]];
 puff(A,'#ff7a1a',18);puff(A,'#ff7a1a',0);puff(A.map(([x,y,r])=>[x*.8,y+4,r*.72]),'#ffc52e',0);puff(A.map(([x,y,r])=>[x*.55,y+10,r*.42]),'#fff6c9',0);
 for(let i=0;i<9;i++){const u=-PI+ (i+.5)*PI/9,r0=196,r1=232+(i%2)*26;P(c,null,12,g=>{g.moveTo(Math.cos(u)*r0,-190+sin(u)*r0*.8);g.lineTo(Math.cos(u)*r1,-190+sin(u)*r1*.8)})}
 P(c,'#f6c39b',9,g=>{g.moveTo(-128,-66);g.lineTo(-86,-88);g.lineTo(-52,-60);g.lineTo(-14,-92);g.lineTo(26,-62);g.lineTo(66,-90);g.lineTo(128,-66);g.bezierCurveTo(136,80,70,142,0,142);g.bezierCurveTo(-70,142,-136,80,-128,-66)});
 for(const i of[-1,1]){ell(c,i*50,-4,40,44,'#fff',8);c.fillStyle=INK;c.beginPath();c.arc(i*50,-4,9,0,7);c.fill()}
 ell(c,0,88,30,36,'#7a1f3a',8)}
function hand(){ // Hand vors Gesicht
 limb(c,[250,330],[215,170],[62,74],62,'#4f88d8');
 for(const [x,y,a] of[[-104,-58,-.25],[-66,-88,-.08],[-22,-98,.06],[24,-84,.2]])limb(c,[x*.45+18,18],[x*.8,y*.4],[x,y],34,'#ffd9c0');
 ell(c,18,34,70,58,'#ffd9c0',8,.3);c.fillStyle='#ffd9c0';c.beginPath();c.ellipse(-2,6,58,36,.1,0,7);c.fill();limb(c,[60,30],[96,0],[92,-34],32,'#ffd9c0')}
function popcorn(){
 poly(c,[[-98,120],[98,120],[72,330],[-72,330]],'#fff',9);for(const k of[-2,0,2])poly(c,[[k*36-16,124],[k*36+16,124],[k*28+12,330],[k*28-12,330]],'#e8262e',0);poly(c,[[-98,120],[98,120],[72,330],[-72,330]],null,9);
 for(const [x,y] of[[-76,112],[-38,96],[2,108],[40,94],[78,112],[-56,82],[20,78],[-16,72],[58,76]])ell(c,x,y,25,21,'#fff1b8',6);
 ell(c,-120,16,19,16,'#fff1b8',6);ell(c,138,-34,17,15,'#fff1b8',6)}

/* ---------- Erzaehlkasten ---------- */
function capbox(lines,x,y,a,fs=70,r=-.015){if(a<=0)return;c.save();c.translate(x,y);c.rotate(r);const q=back(a);c.scale(q,q);c.font=fs+'px Comic';c.textAlign='center';c.textBaseline='middle';const w=Math.max(...lines.map(l=>c.measureText(l).width))/2+44,h=lines.length*fs*.6+30;c.fillStyle=INK;c.fillRect(-w+14,-h+16,w*2,h*2);poly(c,[[-w,-h],[w,-h],[w,h],[-w,h]],'#ffd23f',9);c.fillStyle=INK;lines.forEach((l,i)=>c.fillText(l,0,(i-(lines.length-1)/2)*fs*1.18+3));c.restore()}
/* ---------- Umzugskarton (Mitte unten bei 0,0) ---------- */
function mbox(x,y,w,h,txt,o={}){c.save();c.translate(x,y);c.rotate(o.r||0);if(o.open){poly(c,[[-w/2,-h],[-w/2-46,-h-44],[-w/2+30,-h-54],[-w/2+60,-h]],'#e3b57c',7);poly(c,[[w/2,-h],[w/2+46,-h-44],[w/2-30,-h-54],[w/2-60,-h]],'#e3b57c',7)}
 poly(c,[[-w/2,-h],[w/2,-h],[w/2,0],[-w/2,0]],o.col||'#cf9a5f',8);if(!o.open){c.fillStyle='rgba(255,240,200,.55)';c.fillRect(-26,-h+4,52,h*.3)}
 if(txt){let f=Math.min(60,h*.36);c.font=f+'px Anton';while(c.measureText(txt).width>w-36)c.font=(--f)+'px Anton';c.fillStyle=INK;c.textAlign='center';c.textBaseline='middle';c.fillText(txt,0,-h*.42)}c.restore()}

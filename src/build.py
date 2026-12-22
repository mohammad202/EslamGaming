import re
t=open('arena_game.js').read();W=open('world.js').read();F=open('flow.js').read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(a[:90],t.count(a)); t=t.replace(a,b)
def cut(a,b,new):
    global t
    i=t.index(a);j=t.index(b,i);o=t[i:j];t=t[:i]+new+t[j:];return o
# header
r("const R=17; // courtyard radius\n","");r("cam=new T.PerspectiveCamera(55,1,.1,500)","cam=new T.PerspectiveCamera(58,1,.15,1100)");r("0x5d4c8c,.0085","0x2c3b52,.0052")
r("0xc9c4f2,0x2c2c60,.9","0x9fb4d8,0x3a3f52,.78");r("toneMappingExposure=1.12","toneMappingExposure=1");r("0xffdcc6,1.35),SD=V(9,22,24)","0xc4d8ff,1.05),SD=V(-21,30,42)")
r("{left:-15,right:15,top:15,bottom:-15,near:1,far:70}","{left:-36,right:36,top:36,bottom:-36,near:1,far:150}");r("sun.shadow.bias=-.0006","sun.shadow.bias=-.0009;sun.shadow.normalBias=.03")
# scenery -> city
sc_=t[t.index("{const sky="):t.index("const std=")]
sky=sc_[:sc_.index(" // cube ranges")].replace("SphereGeometry(380,32,20)","SphereGeometry(900,40,24)").replace("PlaneGeometry(190,190)","PlaneGeometry(470,470)").replace("moon.position.set(0,62,300);moon.lookAt(0,20,0)","moon.position.set(-215,150,740);moon.lookAt(0,60,0)")
sky+=""" const C=[];for(let d=176;d<360;d+=17){const n=Math.round(2*PI*d/18);for(let i=0;i<n;i++){const a=(i+(d*3%2)/2)/n*2*PI,m=Math.abs(angd(a,PI/2));C.push([Math.cos(a)*d,5+(d-150)*.27*clamp(m*1.25-.12)*(.55+.75*cr())+crr(0,6),Math.sin(a)*d,d])}}
 const im=new T.InstancedMesh(new T.BoxGeometry(13.6,1,13.6).translate(0,.5,0),new T.MeshLambertMaterial({color:0xc4c2dc}),C.length),o=new T.Object3D(),c=new T.Color();C.forEach(([x,h,z,d],i)=>{o.position.set(x,-3,z);o.rotation.y=PI/4;o.scale.set(1,Math.round(h/4)*4+3,1);o.updateMatrix();im.setMatrixAt(i,o.matrix);const q=cr();im.setColorAt(i,c.set(q>.965?'#d09a7c':d<230?(q<.75?'#2f7da6':'#2f5f9f'):d<290?(q<.7?'#6b55a6':'#5a4796'):(q<.8?'#a683bd':'#8a6db0')))});im.frustumCulled=false;sc.add(im)}
"""
wat=sc_[sc_.index("const water=")+12:].replace("PlaneGeometry(700,700)","PlaneGeometry(2400,2400)").replace("length(w.xz)-18.2","length(w.xz)-137.").replace("smoothstep(8.,170.,L)","smoothstep(20.,420.,L)").replace("position.y=-1.1","position.y=-2.1").replace("vec3(.09,.10,.26),vec3(.40,.31,.56)","vec3(.05,.08,.12),vec3(.17,.23,.32)").replace("vec3(.86,.47,.30)","vec3(.55,.66,.82)")
assert "137." in wat and "2400" in wat
cut("/* ---------- scenery ---------- */","/* ---------- particles",W.replace("SKYSRC",open("sky.js").read()).replace("WATER\n",wat))
# questions
r('/* ---------- renderer and light','let SKYM;\n/* ---------- renderer and light')
i=t.index("const QZ=[");qz=t[i:t.index("]];",i)]+"""],
['خدمة «أمن» توصل الجهات بخدمات مين؟',['الأمن العام','وزارة التجارة','البريد السعودي','هيئة السياحة'],'«أمن» تقدم خدمات المديرية العامة للأمن العام للجهات بدون زيارة مكاتبها.','موقع علم'],
['وش تسوي خدمة «نذير»؟',['تحدّث بيانات عملائك تلقائيًا','تنذر عن الأمطار','تجدد رخصة القيادة','تحجز مواعيد الجوازات'],'«نذير» تبقي سجلات الأشخاص محدّثة بربطها بالبيانات الحكومية.','موقع علم'],
['خدمة «راية» ترسل رسائلها لأي أرقام؟',['المسجلة في أبشر','كل أرقام المملكة','أرقام الموظفين فقط','الأرقام الدولية'],'«راية» ترسل للأرقام المسجلة في أبشر وتؤكد وصول الرسالة.','موقع علم'],
['«وشج» بوابة لأي مجال؟',['الشحن الجوي','التعليم الإلكتروني','الصيد البحري','التأمين الطبي'],'«وشج» لتراخيص وكالات الشحن الجوي وتتبع الشحنات.','موقع علم'],
['وش يصدر الناقل عن طريق «بيان»؟',['وثيقة نقل البضائع','رخصة بناء','تأشيرة عمل','تقرير طبي'],'«بيان» لإصدار وثائق شحن البضائع والتحقق من حالة الشحنة.','موقع علم'],
['خدمة «إسعاف» موجهة لمين؟',['المستشفيات','شركات التأجير','المدارس','المطاعم'],'«إسعاف» تدير طلبات سيارات الإسعاف وتوجيهها وسجلات المرضى.','موقع علم'],
['كم سهم طرحت علم في اكتتابها؟',['24 مليون','5 ملايين','80 مليون','150 مليون'],'طرحت 24 مليون سهم.','صندوق الاستثمارات العامة'],
['كم صارت حصة صندوق الاستثمارات العامة في علم بعد الاكتتاب؟',['67%','51%','30%','95%'],'نزلت من 100% إلى 67% بعد الطرح.','أرقام'],
['كم ارتفع سهم علم في أول يوم تداول؟',['30%','3%','10%','55%'],'أغلق عند 166.40 ريالًا، بارتفاع 30%.','IPOX'],
['مين كان المستشار المالي ومدير اكتتاب علم؟',['الرياض المالية','الراجحي المالية','الأهلي المالية','جدوى للاستثمار'],'الرياض المالية كانت المستشار المالي ومدير الاكتتاب.','أرقام'],
['كم قيمة صفقة استحواذ علم على ثقة؟',['3.4 مليار ريال','340 مليون ريال','12 مليار ريال','1 مليار ريال'],'قُدّرت الصفقة بـ 3.4 مليار ريال.','أرقام'],
['أي شركة تأسست عام 2009 وكانت مملوكة بالكامل لعلم وقت إدراجها؟',['تبادل','هيوماين','تسامى','بدائل'],'تبادل، الشركة السعودية لتبادل المعلومات إلكترونيًا.','أرقام'],
['في أي عام انطلقت بوابة «تم» بشكلها المتكامل؟',['2012','1995','2019','2005'],'انطلقت بشكلها المتكامل عام 2012، ومعها خدمة الشهادات الطبية.','سعوديبيديا'],
['وش تسوي خدمة «إدارة بيانات»؟',['تجمع البيانات وتنظفها وتحللها','تصدر جوازات السفر','تؤجر السيارات','تبيع أجهزة الجوال'],'تجمع البيانات وتنظفها وتحللها وتؤرشفها عشان القرار يكون أسرع.','موقع علم'],
['خدمة «نقل» تخدم مين؟',['الأفراد والمنشآت في نشاط النقل','الطلاب المبتعثين','الصيادين','المرضى'],'«نقل» للتقديم على التراخيص وإنهاء إجراءات النقل عن بعد.','موقع علم'],
['برنامج «يقين رواد» موجه لمين؟',['رواد الأعمال','طلاب المدارس','المتقاعدين','السياح'],'برنامج من علم لرواد الأعمال مرتبط بخدمة يقين.','موقع علم'],
['«واحد» نظام موحد لأي معلومات؟',['المعلومات الصحية','نتائج المباريات','أسعار الأسهم','حالة الطقس'],'«واحد» نظام معلومات صحية موحد.','موقع علم'],
['«التصاريح الأمنية» من علم تخدم العاملين وين؟',['المطارات','الملاعب','المدارس','المولات'],'بوابة الطيران المدني لتصاريح دخول العاملين في المطارات.','موقع علم']];
"""
i=t.index("const UP=[");up=t[i:t.index("\n",i)+1]
# flow
cut("function newRun(){","/* ---------- combat ---------- */","")
i=t.index("/* ---------- flow ---------- */");j=t.index("$('pz').onclick=");t=t[:i]+up+qz+F+t[j:]
cut("function hud(){","\n","function hud(){$('hp').style.transform=$('hl').style.transform=`scaleX(${clamp(P.hp/P.mx)})`;$('sh').style.transform=`scaleX(${clamp((P.sh||0)/P.mx)})`;$('ki').style.transform=`scaleX(${P.ki/100})`;$('kb').classList.toggle('full',P.ki>=100);$('sc').textContent=G_.score;$('wn').textContent=AR.on?(G_.st?`حي ${G_.st.n}: المرحلة ${G_.ch*5+G_.wave+1} من 20`:'المواجهة الأخيرة'):`${G_.gem}/${GEMS.length} معيّن`;$('kun').innerHTML=[...Array(P.km)].map((_,i)=>`<i class=\"${i<Math.floor(P.kn)?'':'off'}\"></i>`).join('')}")
# boss question uses resume()
r("G_.pause=G_.quiz=true;ask('سؤال الحسم","ask('سؤال الحسم");r("ok=>{G_.pause=G_.quiz=false;$('touch').hidden=false;if(ok)","ok=>{resume();if(ok)")
r("تفادى أول","تفادى أول",0) if 0 else None
r("G_.left--;if(b)G_.win=1.8;else if(G_.left<=0)G_.clr=1.1","if(e.roam){G_.score+=150;hud()}else{G_.left--;if(b)G_.win=1.8;else if(G_.left<=0&&AR.on)G_.clr=1.1}")
r("d*=hard?1.75:1.2;P.hp-=d;","d*=(hard?1.75:1.2)*(1+G_.ch*.14);if(P.sh>0){const s=Math.min(P.sh,d);P.sh-=s;d-=s;FX.cl()}P.hp-=d;")
r("G_.hurtN++;P.hits=0;","G_.hurtN++;P.hits=0;P.rt=0;")
# movement on uneven ground
r("if(P.y>0||P.vy>0){P.vy-=22*d;P.y+=P.vy*d;if(P.y<=0){P.y=0;P.vy=0;if(P.st=='jump'){P.st='free';noi(.07,.2,300)}}}","P.g=floorAt(P.pos,P.y);if(P.y>P.g+.01||P.vy>0){if(P.st=='free'&&P.y>P.g+.15){P.st='jump';P.t=.7;P.dj=P.air=P.at=P.dn=P.ad=P.fl=0}P.vy-=(P.vy>0?34:46)*d;P.y+=P.vy*d;if(P.y<=P.g){P.y=P.g;P.vy=0;if(P.st=='jump'){P.st='free';noi(.07,.2,300);if(P.pad!=null)P.pad=0}}}else if(P.y<P.g){P.y=P.g;P.vy=0}")
r("P.pos.addScaledVector(P.v,d);const r=Math.hypot(P.pos.x,P.pos.z);if(r>R-.2)P.pos.multiplyScalar((R-.2)/r);","P.pos.addScaledVector(P.v,d);if(AR.on)hold(P.pos,AR,.2);hold(P.pos,{x:0,z:0,r:NR},1.2);solid(P.pos,.42,P.y);")
r("P.vy=8.2;P.y=.01;P.air=0;P.at=0;","{const p=!AR.on&&padAt();if(p)return launch(p)}P.vy=10;P.y+=.02;P.air=P.at=P.dn=P.ad=P.fl=0;P.dj=1;P.pad=0;")
r("if(s=='jump'){if(a=='K'||a=='J')","if(s=='jump'){if(a=='S'){if(P.dj){use();P.dj=0;P.vy=9;P.t=0;P.fl=1;P.pad=0;noi(.12,.25,700);sparks(P.pos.clone().setY(P.y+.1),10,0x8fd9f2,3)}return}if(a=='K'||a=='J')")
r("if(m){P.v.x=lerp(P.v.x,m.x*7,d*5);P.v.z=lerp(P.v.z,m.z*7,d*5)}","P.pad-=d;if(m&&!(P.pad>0)){const s=6.4+2.6*(P.rt||0);P.v.x=lerp(P.v.x,m.x*s,d*5);P.v.z=lerp(P.v.z,m.z*s,d*5)}")
r("P.y>.05?'jump'","P.y>P.g+.1?'jump'");r("if(P.y<=0&&P.t>.2)","if(P.y<=P.g+.01&&P.t>.2)")
r("if(m){const s=7.4*P.sp;","if(m){P.rt=E.some(q=>!q.gone&&q.pos.distanceTo(P.pos)<17)?0:Math.min(1,(P.rt||0)+d*.75);const s=(7.4+3.4*P.rt)*P.sp;")
r("}else fr();const s=Math.hypot(P.v.x,P.v.z);","}else{P.rt=0;fr()}const s=Math.hypot(P.v.x,P.v.z);")
# one dash, one cut and one dive per jump, so nobody can stay in the air
r("if(a=='L'&&s!='dead'","if(a=='L'&&s!='dive'&&!(P.y>(P.g||0)+.15&&P.ad)&&s!='dead'")
r("P.inv=.34;P.dy=y;","P.inv=.34;P.dy=y;if(P.y>(P.g||0)+.15)P.ad=1;")
r("if(a=='K'){P.st='dive';P.t=0;P.vy=5;","if(a=='K'){if(P.dn)return;P.dn=1;P.st='dive';P.t=0;P.vy=3.5;")
r("if(a=='S'){use();P.st='jump'","if(a=='S'&&P.y>(P.g||0)+.15){P.buf=null;return}if(a=='S'){use();P.st='jump'")
r("f.flip=P.t<.5&&!P.air?","f.flip=P.fl&&P.t<.5&&!P.air?")
# enemies live in a home circle
r("const r=Math.hypot(e.pos.x,e.pos.z);if(r>R-.3)e.pos.multiplyScalar((R-.3)/r);","hold(e.pos,e.home,.3);solid(e.pos,e.r,e.y||0);")
r("if(P.st!='dead'&&!(P.st=='exec'&&P.t<.3)&&e.cd<0&&(busy<cap||b)){","if(g>18||P.y>2.6){wl=e.dir*.3}else if(P.st!='dead'&&!(P.st=='exec'&&P.t<.3)&&e.cd<0&&(busy<cap||b)){")
r("if(E.some","if(E.some",0) if 0 else None
# world step
r("Q=[];","Q=[];",t.count("Q=[];"))
cut("  if(G_.clr>0&&(G_.clr-=rd)<=0","\n else{const f=P.f","  explore(d,rd);if(G_.clr>0&&(G_.clr-=rd)<=0&&P.st!='dead'&&P.st!='exec')return cleared();if(G_.win>0&&(G_.win-=rd)<=0)return bossDown();if(G_.end>0&&(G_.end-=rd)<=0)finish(0)}")
r("&&G_.wave<3?",'&&AR.on&&G_.wave<3?')
r("'طاقتك كاملة، اضغط I'):'')","'طاقتك كاملة، اضغط I'):tuTip())")
r("f.root.position.copy(P.pos);f.root.rotation.y=P.yaw;P.tr.up(d)}","f.root.position.set(P.pos.x,P.y,P.pos.z);f.root.rotation.y=P.yaw;P.tr.up(d)}\n lamps(d);if(lt_){lt_.t+=d;const u=clamp(lt_.t/1.8);LIT.value[lt_.i]=lerp(.2,.72,u)*(u<1&&Math.random()<.3?.4:1);if(u>=1)lt_=null}if(wall.visible)wall.material.uniforms.t.value=time,wall.material.uniforms.o.value=Math.min(1,wall.material.uniforms.o.value+d*1.5);else wall.material.uniforms.o.value=0;\n GEMS.forEach((g,i)=>{D3.position.set(g.x,g.y+1+Math.sin(time*2+i)*.12,g.z);D3.rotation.set(0,time*1.6+i,0);D3.scale.setScalar(g.got?0:1);D3.updateMatrix();gemM.setMatrixAt(i,D3.matrix)});gemM.instanceMatrix.needsUpdate=true;for(const k of KI){k.s.rotation.y=time*1.4;k.s.position.y=2.5+Math.sin(time*2+k.x)*.1;k.s.visible=k.st!=2}\n CR.forEach((c,i)=>{c.a+=c.v/c.r*d;D3.position.set(Math.sin(c.a)*(c.r+c.o),c.y+Math.sin(time+i)*.4,Math.cos(c.a)*(c.r+c.o));D3.rotation.set(0,c.a+PI/2,0);D3.scale.setScalar(1);D3.updateMatrix();cars.setMatrixAt(i,D3.matrix);carL.setMatrixAt(i,D3.matrix)});cars.instanceMatrix.needsUpdate=carL.instanceMatrix.needsUpdate=true;")
r("if(l.p.y<.02){l.p.set(rnd(-20,17),rnd(8,12),rnd(-17,20))}","if(l.p.y<.02||Math.abs(l.p.x-P.pos.x)>24||Math.abs(l.p.z-P.pos.z)>24)l.p.set(P.pos.x+rnd(-20,17),rnd(1,12)+P.y,P.pos.z+rnd(-17,20));")
r("D3.scale.setScalar(l.s)}else{l.t+=d","D3.scale.setScalar(l.p.distanceToSquared(cam.position)<9?0:l.s)}else{l.t+=d")
r("l.s*(1-u*u):0)}","(l.p.distanceToSquared(cam.position)<3?0:l.s*(1-u*u)):0)}")
r("a:kc.a","a:kc.a",0) if 0 else None
# camera
cut("function camera(d){","const UP=[","""let cpi=0,cyb=0;
function camera(d){const port=innerWidth<innerHeight;if(!G_.on){const a=calm?PI:PI+Math.sin(time*.12)*.16,di=port?6.4:6.6;cam.position.lerp(V(Math.sin(a)*di+P.pos.x,P.y+1.25,Math.cos(a)*di+P.pos.z),1-Math.exp(-d*3));cl.lerp(V(P.pos.x,P.y+(port?2.3:2.05),P.pos.z),1-Math.exp(-d*4));cam.lookAt(cl);cp.copy(cam.position);return}
 const k=inp.k,ro=(k.KeyQ?1:0)-(k.KeyE?1:0);if(ro){cy+=ro*d*2.6;man=1.6}man-=d;const e=E.filter(q=>alive(q)&&q.st!='dying'&&q.pos.distanceTo(P.pos)<21&&P.y<2.6);let tg=null;if(e.length){tg=V();let w=0;for(const q of e){const v=1/(1+q.pos.distanceTo(P.pos));tg.addScaledVector(q.pos,v);w+=v}tg.multiplyScalar(1/w)}
 if(man<0&&P.st!='dead'){if(tg){const g=tg.distanceTo(P.pos);if(g>1.2){const a=angd(cy,yawTo(P.pos,tg));cy+=clamp(a,-1.2,1.2)*(1-Math.exp(-d*(Math.abs(a)>1.1?2.2:1.1)))}}else if(Math.hypot(P.v.x,P.v.z)>3){const a=angd(cy,Math.atan2(P.v.x,P.v.z));if(Math.abs(a)<2.5)cy+=a*(1-Math.exp(-d*1.3))}cpi*=Math.exp(-d*.8)}
 cyb=lerp(cyb,P.y,1-Math.exp(-d*8));let di=(port?7.8:6.3)+(G_.boss?1.3:0)+(tg?0:.7+(P.rt||0)*.9),h=cyb+2.55+cpi+(G_.boss?.5:0),lk=P.pos.clone().setY(cyb+(tg?1.25:1.75)-cpi*.22),a=cy,rt=8;if(tg)lk.lerp(tg.setY(1.3),.22);
 if(kc){const e=P.x;a=kc.a;di=(G_.boss?4.2:3.1)*(port?1.45:1);h=1.35;lk=e.pos.clone().lerp(P.pos,.5).setY(e.h*.6);rt=13}else if(P.st=='dead'){di=4;h=cyb+1.6}
 const c=lk.clone().lerp(V(P.pos.x,lk.y,P.pos.z),.6),p=V(c.x-Math.sin(a)*di,h,c.z-Math.cos(a)*di);let u=1;for(let i=1;i<=12;i++){const q=i/12,x=lerp(P.pos.x,p.x,q),z=lerp(P.pos.z,p.z,q),y=lerp(cyb+1.5,p.y,q);if(BX.some(b=>b.h>3.2&&y<b.h+.2&&x>b.x0-.35&&x<b.x1+.35&&z>b.z0-.35&&z<b.z1+.35)){u=Math.max(.2,(i-1)/12);break}}
 if(u<1){p.x=lerp(P.pos.x,p.x,u);p.z=lerp(P.pos.z,p.z,u);p.y=lerp(cyb+2.1,p.y,u);rt=16}
 cp.lerp(p,1-Math.exp(-d*rt));cl.lerp(lk,1-Math.exp(-d*(rt+3)));cam.position.copy(cp);if(shake>0&&!calm){const s=shake*.32;cam.position.add(V(rnd(-s,s),rnd(-s,s),rnd(-s,s)))}shake=Math.max(0,shake-d*1.9);cam.lookAt(cl)}
""")
# input
cut("[0,1].forEach(i=>$('d'+i)","\n","function setHard(i){hard=i;$('d0').setAttribute('aria-pressed',!i);$('d1').setAttribute('aria-pressed',!!i)}[0,1].forEach(i=>$('d'+i).onclick=()=>setHard(i));")
r("if(!G_.on||G_.pause)return;if(KM[c]","if(!G_.on||G_.pause)return;if(!e.repeat&&c=='KeyF'){e.preventDefault();return useK()}if(!e.repeat&&c=='KeyH'){e.preventDefault();return help()}if(!e.repeat&&c=='KeyT')return nextT();if(!e.repeat&&c=='KeyG'){gOn=!gOn;return say('',gOn?'الأسهم ظاهرة':'الأسهم مخفية',800)}if(KM[c]")
r("if(e.pointerType=='mouse'){act(","if(e.pointerType=='mouse'){if(G_.on&&!G_.pause&&!document.pointerLockElement)relock();act(")
r("addEventListener('pointermove',e=>{if(dr","document.addEventListener('pointerlockchange',()=>{if(!document.pointerLockElement){if(!lkx&&G_.on&&!G_.pause)pause(true);lkx=0}});\naddEventListener('mousemove',e=>{if(document.pointerLockElement&&G_.on&&!G_.pause){cy-=clamp(e.movementX,-90,90)*.0027;cpi=clamp(cpi+clamp(e.movementY,-90,90)*.009,-1.9,6);man=1.5}});\naddEventListener('pointermove',e=>{if(dr")
r("cy-=(e.clientX-dr.x)*.008;dr.x=e.clientX;man=2","cy-=(e.clientX-dr.x)*.008;cpi=clamp(cpi+(e.clientY-dr.y)*.02,-1.9,6);dr.x=e.clientX;dr.y=e.clientY;man=2");r("dr={i:e.pointerId,x:e.clientX}","dr={i:e.pointerId,x:e.clientX,y:e.clientY}")
r("cam.fov=innerWidth<innerHeight?64:55;","cam.fov=innerWidth<innerHeight?66:58;fxSize();")
# post: soft bloom and grade
r("function size(){","""/* ---------- light bloom: bright parts, two blurs, soft grade ---------- */
let fxOn=true,rtA,rtB,rtC,rtD,rtE;const GL2=ren.capabilities.isWebGL2,fq=new T.Mesh(new T.PlaneGeometry(2,2)),fc=new T.OrthographicCamera(-1,1,1,-1,0,1),fs_=new T.Scene();fq.frustumCulled=false;fs_.add(fq);
const pass=(f,u)=>new T.ShaderMaterial({uniforms:u,depthTest:false,depthWrite:false,vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:'varying vec2 v;'+f});
const mBr=pass('uniform sampler2D a;uniform vec2 p;void main(){vec3 c=vec3(0.);for(int i=0;i<4;i++){vec2 o=vec2(i<2?-1.:1.,(i==0||i==2)?-1.:1.);c+=texture2D(a,v+o*p).rgb;}c*=.25;float l=max(c.r,max(c.g,c.b));gl_FragColor=vec4(c*smoothstep(.66,1.,l),1.);}',{a:{value:null},p:{value:new T.Vector2}}),
 mBl=pass('uniform sampler2D a;uniform vec2 d;void main(){vec3 c=texture2D(a,v).rgb*.227;c+=(texture2D(a,v+d*1.385).rgb+texture2D(a,v-d*1.385).rgb)*.316;c+=(texture2D(a,v+d*3.231).rgb+texture2D(a,v-d*3.231).rgb)*.0703;gl_FragColor=vec4(c,1.);}',{a:{value:null},d:{value:new T.Vector2}}),
 mCo=pass('uniform sampler2D a,b,c;void main(){vec3 x=texture2D(a,v).rgb,g=texture2D(b,v).rgb*.34+texture2D(c,v).rgb*.44;x=1.-(1.-x)*(1.-g);vec2 q=v-.5;x*=1.-dot(q,q)*.55;gl_FragColor=vec4(x,1.);}',{a:{value:null},b:{value:null},c:{value:null}});
function fxSize(){if(!fxOn)return;const w=Math.max(2,innerWidth*pr|0),h=Math.max(2,innerHeight*pr|0),o={minFilter:T.LinearFilter,magFilter:T.LinearFilter,format:T.RGBAFormat};for(const q of[rtA,rtB,rtC,rtD,rtE])q&&q.dispose();rtA=GL2?new T.WebGLMultisampleRenderTarget(w,h,o):new T.WebGLRenderTarget(w,h,o);rtA.texture.encoding=T.sRGBEncoding;const n=k=>new T.WebGLRenderTarget(Math.max(1,w/k|0),Math.max(1,h/k|0),{...o,depthBuffer:false});rtB=n(4);rtC=n(4);rtD=n(12);rtE=n(12)}
function blit(m,to){fq.material=m;ren.setRenderTarget(to);ren.render(fs_,fc)}
function draw(){if(!fxOn)return ren.render(sc,cam);ren.setRenderTarget(rtA);ren.render(sc,cam);const sh=ren.shadowMap.autoUpdate;ren.shadowMap.autoUpdate=false;const bl=(s,d,x,y)=>{mBl.uniforms.a.value=s.texture;mBl.uniforms.d.value.set(x/s.width,y/s.height);blit(mBl,d)};
 mBr.uniforms.a.value=rtA.texture;mBr.uniforms.p.value.set(1/rtA.width,1/rtA.height);blit(mBr,rtB);bl(rtB,rtC,1,0);bl(rtC,rtB,0,1);bl(rtB,rtD,1.5,0);bl(rtD,rtE,0,1.2);bl(rtE,rtD,1.6,0);bl(rtD,rtE,0,1.6);mCo.uniforms.a.value=rtA.texture;mCo.uniforms.b.value=rtB.texture;mCo.uniforms.c.value=rtE.texture;blit(mCo,null);ren.shadowMap.autoUpdate=sh}
function size(){""")
r("ren.render(sc,cam);music();","draw();music();")
r("pr*=.8;ren.setPixelRatio(pr);size()}else if(ren.shadowMap.enabled){ren.shadowMap.enabled=false;sun.castShadow=false}","pr*=.8;ren.setPixelRatio(pr);size()}else if(sun.castShadow)sun.castShadow=false;else if(fxOn){fxOn=false;ren.setRenderTarget(null)}")
r("camera(rd);$('hurt')","camera(rd);if(G_.on){objective();if((mmT-=rd)<0){mmT=.05;minimap()}const n=Math.ceil(G_.hc);const f=AR.on;$('hb').hidden=!f&&!pzN&&!DD.some(q=>q.pz.act);$('hb').textContent=!f?(hasMouse?'تلميح H':'تلميح'):n>0?`مساعدة (${n})`:hasMouse?'مساعدة H':'مساعدة';$('hb').disabled=f&&n>0}$('hurt')")
cut("P.pos.set(0,0,-5);P.yaw=.35;P.hp=P.mx=100;$('go').disabled=false","requestAnimationFrame(loop);","""placeP(0,-16,0);cam.position.set(0,1.3,-23);
Promise.race([document.fonts?document.fonts.load('700 40px "IBM Plex Sans Arabic"','حي يقين'):0,new Promise(r=>setTimeout(r,1800))]).catch(()=>{}).then(()=>{dress();base();paintSym();menu();Net.init().catch(()=>{}).then(()=>{if(!G_.on)menu()})});
""")
cut("  const br=E.find","\n","  hints(rd);")
r("explore(d,rd);","explore(d,rd);magicUp(d);pzUp(d);weather(rd);rainSnd();")
r("function act(a){if(!G_.on||G_.pause)return;","function act(a){if(!G_.on||G_.pause)return;flashK(a);")
r(" else if(P.st=='ki'){"," else if(P.st=='cast'){fr();pose=P.t<.2?POSE.sign:POSE.b5;k=22;if(!P.md&&P.t>.2){P.md=1;fire_(P.mi)}if(P.t>.5)P.st='free'}\n else if(P.st=='ki'){")
r("if(!e.repeat&&c=='KeyH')","if(!e.repeat&&/^Digit[1-4]$/.test(c))return cast(c[5]-1);if(!e.repeat&&c=='KeyH')")
r("const tip=t=>{if($('tip').textContent!=t)$('tip').textContent=t};","const tip=t=>tipK(t);")
# the eased camera can still cut a corner: never leave it inside a wall
r("cam.position.copy(cp);if(shake>0","if(BX.some(b=>b.h>3.2&&cp.y<b.h+.15&&cp.x>b.x0-.3&&cp.x<b.x1+.3&&cp.z>b.z0-.3&&cp.z<b.z1+.3))cp.copy(p);solid(cp,.3,cp.y);cam.position.copy(cp);if(shake>0")
import json
for q,o in {'مين يستفيد من خدمة «مقيم»؟':['المستشفيات في إدارة سيارات الإسعاف','شركات الشحن الجوي والمستودعات','الصيادون وملّاك القوارب الخاصة'],'وش صار لعلم في عام 2007؟':['أُدرجت في السوق المالية السعودية','استحوذت على ثقة','تأسست لأول مرة'],'أي شركة وقّعت علم اتفاقية الاستحواذ عليها في يناير 2025؟':['هيوماين للذكاء الاصطناعي','موبايلي','تسامى'],'وش تقدم خدمة «إشارة»؟':['إدارة إشارات المرور والتقاطعات','تنبيهات الطقس والأمطار','تتبع الشحنات الجوية'],'كيف يتعرف «كاشف» على حالة المركبة؟':['يفحص المحرك في محطة خاصة','يتصل بالسائق على جواله','يقيس وزنها'],'وش تنقل خدمة «إفادة»؟':['مخالفات المرور والحوادث','رسائل الجوال','بيانات الشحن الجوي'],'«وصل» تربط شركات النقل البري بأي جهة؟':['وزارة الصحة','المديرية العامة لحرس الحدود','الدفاع المدني'],'وش تسوي خدمة «نذير»؟':['تنذر السكان عن الأمطار والسيول','تجدد رخصة القيادة','تحجز مواعيد الجوازات'],'وش يصدر الناقل عن طريق «بيان»؟':['رخصة بناء للمستودعات','تأشيرة عمل للسائقين','تقرير طبي'],'وش تسوي خدمة «إدارة بيانات»؟':['تصدر جوازات السفر للمواطنين','تؤجر السيارات للشركات والأفراد','تبيع أجهزة الجوال'],'خدمة «نقل» تخدم مين؟':['الطلاب المبتعثين خارج المملكة','المرضى والأطباء في المستشفيات الحكومية','الصيادين'],'«واحد» نظام موحد لأي معلومات؟':['نتائج المباريات والدوري','أسعار الأسهم','حالة الطقس'],'«التصاريح الأمنية» من علم تخدم العاملين وين؟':['الملاعب الرياضية','المدارس','المولات'],'كم كان سعر الطرح النهائي لسهم علم؟':['32 ريالًا','75 ريالًا','300 ريالًا']}.items():
    i=t.index("['"+q+"',[");i=t.index(",[",i)+2;i2=t.index("',",i)+2;j=t.index("]",i2);t=t[:i2]+",".join("'"+x+"'" for x in o)+t[j:]
open('game.js','w').write(t)
# ---- html
h=open('arena_index.html').read()
def s(a,b):
    global h
    assert a in h,a; h=h.replace(a,b,1)
h=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="لعبة أكشن وأسئلة في عالم مفتوح: ساموراي يحرر خمسة أحياء في مدينة علم الليلية، يحل لغزًا في كل حي، ويقاتل ويقفز على الأسطح ويتبع مسارًا مضيئًا، والإجابة عن أسئلة شركة علم تعطيه درعًا وعلاجًا وقوى ونقاطًا. A 3D open-world samurai action and trivia game in a neon night city about Elm company, in navy, purple, blue and orange.">',h)
s(".bar.ki{",".bar .shl{background:#5cc6ef;opacity:.9;top:auto;height:4px}.bar.ki{")
s('<i id="hp"></i>','<i id="hp"></i><i class="shl" id="sh"></i>')
s("</style>\n<div id=\"hud\" hidden>","""#sym{display:block;width:92px;margin-top:10px;filter:drop-shadow(0 1px 5px #12153a)}
#mm{position:absolute;inset:auto 18px 18px auto;width:168px;height:168px;border-radius:50%;border:2px solid #ffffff40}
#wp{position:absolute;left:0;top:0;text-align:center;font-weight:600;font-size:14px;white-space:nowrap;text-shadow:0 1px 6px #12153a}#wp i{display:block;width:22px;height:13px;margin:0 auto 3px;background:#ff8a62;clip-path:polygon(50% 0,100% 50%,50% 100%,0 50%)}
#ms{position:absolute;top:150px;inset-inline-start:18px;width:270px;text-align:start;pointer-events:auto;cursor:pointer;background:#1b1f42b8;border:0;border-inline-start:3px solid var(--accent);border-radius:12px;padding:11px 14px;color:var(--ink);font:400 14.5px/1.55 var(--font-arabic)}
#ms b{display:block;font-size:16.5px;line-height:1.35;margin-bottom:2px}#ml{display:flex;gap:6px;margin-top:8px;font-size:13px}#ml i{font-style:normal;flex:1;text-align:center;border-radius:99px;background:#ffffff14;color:var(--ink-muted);padding:1px 0}#ml .d{background:#2f8fbd;color:#fff}#ml .n{background:var(--accent);color:#1b1f42;font-weight:600}.kill #ms{opacity:0}
#hb,#act{pointer-events:auto}#hb{margin-top:8px;padding:6px 16px;font-size:14px}#hb:disabled{opacity:.55}
#act{position:absolute;bottom:23%;left:50%;transform:translateX(-50%);font-size:17px;padding:10px 30px}
@media(max-width:760px),(hover:none){#mm{inset:112px 18px auto auto;width:104px;height:104px}#sym{position:absolute;top:0;inset-inline-start:calc(100% + 10px);width:58px;margin:0}#act{bottom:44%}#msg{top:44%}#ms{top:226px;width:min(56vw,236px);font-size:13.5px;padding:8px 11px}#ms b{font-size:15px}#ml{font-size:12.5px;gap:4px}#ms.pz #ml{display:none}#ms.pz{width:min(60vw,250px);font-size:13px;line-height:1.4}#wn{font-size:13px}#cmb{top:36%}}
</style>
<div id="hud" hidden>""")
s('<div id="kun" role="img" aria-label="الكوناي"></div></div>','<div id="kun" role="img" aria-label="الكوناي"></div><svg id="sym" viewBox="190 465 890 742" role="img" aria-label="قطع الشعار المضاءة"></svg></div><button id="ms" aria-label="المهمة. اضغط لتبديل الهدف"><b id="mh"></b><span id="mb"></span><span id="ml"><i>لغز</i><i>معركة</i><i>أسئلة</i></span></button><div id="hd"><canvas id="mm" width="240" height="240" aria-label="الخريطة"></canvas><div id="wp" hidden><i></i><span></span></div></div><button class="m-btn accent" id="act" hidden>جاوب السؤال</button>')
s('<span id="wn"></span></div>','<span id="wn"></span><br><button class="m-btn" id="hb" hidden>مساعدة</button></div>')
s("قاتل الموجات، وجاوب عن علم عشان تكسب قوتك.","حل لغز كل حي، حرره بسيفك، وجاوب عن علم عشان يرجع النور.")
s("<kbd>Q E</kbd>الكاميرا</span>","<kbd>H</kbd>مساعدة بسؤال</span><span><kbd>F</kbd>كشك الأسئلة</span><span><kbd>الماوس</kbd>الكاميرا والضرب</span><span><kbd>Space ×2</kbd>قفزة مزدوجة</span><span><kbd>P</kbd>إيقاف</span>")
s('<p id="bs" style="margin:0"></p>','<div class="row"><button class="m-btn" id="nw" hidden>رحلة جديدة</button></div><p id="bs" style="margin:0"></p>')
h=re.sub(r'<div class="keys">.*?</div>\n','<div class="keys"><span><kbd>WASD</kbd>حركة</span><span><kbd>الماوس</kbd>كاميرا وضرب</span><span><kbd>J K</kbd>سريعة وقوية</span><span><kbd>L</kbd>تفادي</span><span><kbd>Space</kbd>قفز، ومرتين أعلى</span><span><kbd>U</kbd>كوناي</span><span><kbd>I</kbd>العاصفة</span><span><kbd>F H</kbd>أسئلة ومساعدة</span></div>\n',h,flags=re.S)
s("linear-gradient(#0a1c2200,#0a1c2200 40%,#0a1c22d9)" if "#0a1c2200" in h else "linear-gradient(#171a3b00,#171a3b00 40%,#171a3bd9)","linear-gradient(#171a3bd0,#171a3b40 34%,#171a3b20 55%,#171a3bf0 82%)")
s("أطول كومبو","معيّن مجموع")
s('شوغن الضباب<div class="bar">','<span id="bn"></span><div class="bar">')
s('معيّن مجموع','مرحلة')
s('<div class="row"><button class="m-btn" id="nw" hidden>','<div class="row"><button class="m-btn" id="ab" hidden></button><button class="m-btn" id="bb">لوحة الصدارة</button><button class="m-btn" id="nw" hidden>')
s('<button class="m-btn" id="hm">من البداية</button>','<button class="m-btn" id="b2">لوحة الصدارة</button><button class="m-btn" id="hm">من البداية</button>')
s('<div class="ov" id="paused"','''<style>
.accent2{border-color:var(--accent)!important;color:#ffb598!important}#cl{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;margin:6px 0 24px}#cl span{background:var(--surface-1);border-radius:99px;padding:7px 18px;font-weight:600}
.dlg{z-index:5;background:#171a3be6}#af{display:grid;gap:12px;max-width:340px;margin:14px auto 0;text-align:start}#af input{width:100%;min-height:48px;border-radius:14px;border:1px solid var(--line);background:var(--surface-1);color:var(--ink);font:500 17px var(--font-arabic);padding:8px 14px;margin-top:4px}#ae{color:#ffb0a0;margin:0;min-height:1.6em;font-size:15px}
#lw{max-height:52vh;overflow:auto;border-radius:14px;margin:12px 0 18px}#lw table{width:100%;border-collapse:collapse;font-size:16px;background:var(--surface-1)}#lw th,#lw td{padding:9px 10px;text-align:start;font-variant-numeric:tabular-nums}#lw th{position:sticky;top:0;background:#363a74;font-weight:600;font-size:14px}#lw tr+tr td{border-top:1px solid #ffffff14}#lw .me td{background:var(--accent);color:#1b1f42;font-weight:700}
@media(max-width:480px){#lw th,#lw td{padding:8px 6px;font-size:14px}}
</style>
<div class="ov" id="chap" hidden><div><h2 id="ct"></h2><p id="cs"></p><div id="cl"></div><button class="m-btn accent" id="cg">ابدأ الفصل</button></div></div>
<div class="ov dlg" id="acct" hidden><div><h2 id="at"></h2><form id="af"><label>اسمك في لوحة الصدارة<input id="an" maxlength="24" autocomplete="nickname" required></label><label id="ap">كلمة المرور<input id="apw" type="password" minlength="8" maxlength="100"></label><p id="ae" role="alert"></p><div class="row"><button class="m-btn accent" id="ao"></button><button type="button" class="m-btn" id="aw"></button><button type="button" class="m-btn" id="ax">رجوع</button></div></form></div></div>
<div class="ov dlg" id="lb" hidden><div><h2>لوحة الصدارة</h2><p id="ls" role="status"></p><div id="lw" hidden><table><thead><tr><th>#</th><th>اللاعب</th><th>النقاط</th><th>المراحل</th><th>الإجابات</th></tr></thead><tbody id="lt"></tbody></table></div><button class="m-btn" id="lx">رجوع</button></div></div>
<div class="ov" id="paused"''')
s('حل لغز كل حي، حرره بسيفك، وجاوب عن علم عشان يرجع النور.','20 خدمة من علم، وكل خدمة مرحلة. حل لغزها، حررها، وجاوب عنها.')
s('</style>\n<div id="hud" hidden>','''#kb2{position:absolute;bottom:18px;left:18px;right:204px;display:flex;flex-wrap:wrap;justify-content:center;gap:6px;direction:rtl;font-size:13.5px;text-shadow:0 1px 5px #12153a}
#kb2 span{display:flex;align-items:center;gap:6px;padding:4px 10px 4px 12px;border-radius:99px;background:#1b1f4299;color:var(--ink-muted)}#hud kbd{direction:ltr;font:700 13px var(--font-numeric);background:#ffffff24;border-radius:6px;padding:2px 8px;color:var(--ink);text-shadow:none}
#tip{line-height:1.9}#tip kbd{font-size:19px;background:var(--ink);color:#1b1f42;padding:3px 13px;margin:0 4px;box-shadow:0 3px 0 #9d9ac8}#act kbd{background:#1b1f42;color:#fff}
#kb2 .hot,#hb.hot,#btns button.hot{background:var(--accent);color:#1b1f42;font-weight:700;animation:hot .5s infinite alternate}#kb2 .hot kbd{background:#1b1f42;color:#fff}#kb2 .hit,#btns .hit{filter:brightness(1.6)}@keyframes hot{to{box-shadow:0 0 0 6px #e8764f55}}
#mg{position:absolute;bottom:66px;left:18px;right:204px;display:flex;justify-content:center;gap:8px;direction:rtl}#mg button{pointer-events:auto;display:flex;align-items:center;gap:7px;min-height:40px;padding:4px 14px;border-radius:12px;border:2px solid #ffffff22;background:#1b1f4299;color:#a5a2cc;font:600 15px var(--font-arabic);cursor:pointer;touch-action:none}#mg i,#mg u{font-style:normal;text-decoration:none}#mg .on{border-color:var(--c);color:#fff;background:color-mix(in srgb,var(--c) 32%,#1b1f42)}#mg .hot{animation:mh .45s infinite alternate}#mg .hit{filter:brightness(1.8)}@keyframes mh{to{box-shadow:0 0 18px 3px var(--c)}}
#ex{background:#10142ce6}#ex #eh{margin:0;color:#ffb48a;font-weight:600}#ec{position:static;height:auto;width:100%;border-radius:16px;background:#1d2444;margin:12px 0 4px;display:block}#el{margin:12px 0;padding-inline-start:0;list-style:none;counter-reset:n;text-align:start;font-size:18px;line-height:1.7}#el li{counter-increment:n;display:block;position:relative;padding:5px 46px 5px 0}#el li::before{content:counter(n);position:absolute;right:0;top:7px;width:30px;height:30px;line-height:30px;text-align:center;border-radius:50%;background:var(--accent);color:#1b1f42;font-weight:700;font-size:16px}#ex kbd{direction:ltr;font:700 15px var(--font-numeric);background:var(--ink);color:#1b1f42;border-radius:6px;padding:2px 9px}#ex #en{font-size:15px;color:#c9c6e6;margin:6px 0 16px}#hud.ac #tip{bottom:calc(23% + 60px)}
@media(max-width:760px){#el{font-size:16px;line-height:1.6}}@media(max-height:520px){#ex{padding:10px 22px;place-items:start center}#ex h2{font-size:24px}#ec{max-height:118px;object-fit:contain}#el{font-size:15px;margin:4px 0}}
#rot{background:#10142cf5;z-index:9}#rot .m-btn{margin-top:12px}#rph{transform-origin:60px 55px;animation:rph 2.2s infinite}@keyframes rph{0%,25%{transform:rotate(0)}60%,100%{transform:rotate(90deg)}}
#boss{bottom:122px!important}.kill #kb2,.kill #mg{opacity:0}
@media(max-width:900px){#kb2 span{font-size:0;gap:0;padding:3px 5px}#kb2{gap:4px}#mg button{padding:4px 10px;font-size:14px}}
@media(max-width:760px),(hover:none){#boss{bottom:auto!important}}@media(hover:none){#kb2{display:none}#mg{bottom:250px;left:auto;right:10px;display:grid;grid-template-columns:1fr 1fr;gap:6px}#mg button{justify-content:center;min-height:44px;padding:2px 12px;font-size:14px}#mg button:not(.on){opacity:.45}#act{bottom:46%}#tip{bottom:50%}#hud.ac #tip{bottom:calc(46% + 58px)}}@media(hover:none){
#touch #btns{right:0;bottom:0}#msg.on+#tip{opacity:0}
#touch #btns button{position:absolute;left:auto;top:auto;width:58px;height:58px;font-size:14px;padding:0}
#touch #btns [data-a=J]{right:12px;bottom:14px;width:80px;height:80px;font-size:17px}#touch #btns [data-a=K]{right:100px;bottom:12px}#touch #btns [data-a=S]{right:84px;bottom:78px}#touch #btns [data-a=L]{right:14px;bottom:102px}#touch #btns [data-a=U]{right:166px;bottom:14px;width:52px;height:52px;font-size:12.5px}#touch #btns [data-a=I]{right:16px;bottom:168px;width:52px;height:52px;font-size:12.5px}
#touch #ring{left:18px;bottom:16px}#mg{display:flex;gap:6px}#mg button{min-height:42px;gap:5px;padding:2px 9px;font-size:13.5px;border-width:1.5px}#mg button kbd{padding:1px 5px;font-size:12px}
#act{font-size:16px;padding:8px 22px;min-height:46px;white-space:nowrap}#tip{font-size:16px;line-height:1.5}}
@media(hover:none) and (min-height:521px){#tools{flex-direction:row;gap:6px}#tools .m-btn{padding:0 11px;font-size:13px}#me{width:40vw}#sym{display:none}#wv{top:64px}#wv b{font-size:21px}#mm{inset:66px 16px auto auto;width:88px;height:88px}#ms,#ms.pz{top:162px;width:min(62vw,250px);font-size:13px;line-height:1.4;padding:7px 11px}#ml{display:none}#mg{bottom:226px;left:10px;right:10px;justify-content:center}#act{bottom:278px}#tip{bottom:276px}#hud.ac #tip{bottom:330px}#msg{top:auto;bottom:300px}#hud.ac #msg{bottom:334px}#msg b{font-size:28px}}
@media(hover:none) and (max-height:520px){#tools{flex-direction:row;top:10px;gap:6px}#tools .m-btn,#hb{min-height:40px;padding:0 12px;font-size:13px}#wv{top:10px;inset-inline-end:246px;display:flex;flex-direction:row-reverse;align-items:center;gap:9px;height:40px}#wv br{display:none}#wv b{font-size:20px}#wn{white-space:nowrap;font-size:12.5px}#hb{margin:0}
#me{top:12px;width:min(29vw,300px)}#sym{display:none}#mm{inset:60px auto auto 14px;width:84px;height:84px}
#ms,#ms.pz{top:58px;inset-inline-start:84px;width:232px;padding:6px 11px;font-size:12.5px;line-height:1.4}#ms b{font-size:14px}#ml{display:none}#mb{display:none}#ms.pz #mb{display:block}
#mg{bottom:14px;left:140px;right:226px;justify-content:center}#act{left:auto;right:152px;bottom:78px;transform:none}#tip{bottom:64px;left:140px;right:226px}#hud.ac #tip{bottom:64px;right:300px}
#msg{top:36%}#msg b{font-size:26px}#msg span{font-size:14px}#cmb{top:58px;inset-inline-end:112px}#cmb b{font-size:34px}#boss{top:58px;left:112px;right:auto;width:36vw}
#ex{padding:8px 20px;place-items:center}#ex>div{width:min(100%,820px);display:grid;grid-template-columns:1fr 1.15fr;column-gap:20px;align-items:center}#ex h2{font-size:22px;grid-column:1}#ex #eh{display:none}#ec{grid-column:2;grid-row:1/4;margin:0;max-height:none}#el{grid-column:1;font-size:13.5px;line-height:1.5;margin:0}#el li{padding:3px 30px 3px 0}#el li::before{width:22px;height:22px;line-height:22px;font-size:13px;top:3px}#ex #en{display:none}#eg{grid-column:1;padding:6px 24px;font-size:16px;margin-top:6px}}
</style>
<div id="hud" hidden>''')
s('<div class="ov" id="chap" hidden>','<div class="ov" id="ex" hidden><div><p id="eh"></p><h2 id="et"></h2><canvas id="ec" width="640" height="230" role="img" aria-label="مثال متحرك يوضح طريقة الحل"></canvas><ol id="el"></ol><p id="en"></p><button class="m-btn accent" id="eg">فهمت، ابدأ</button></div></div><div class="ov" id="chap" hidden>')
s('<button class="m-btn" id="pz">إيقاف</button>','<button class="m-btn" id="fs" hidden>تكبير</button><button class="m-btn" id="pz">إيقاف</button>')
s('<div class="ov" id="chap" hidden>','<div class="ov" id="rot" hidden><div><svg viewBox="0 0 120 120" width="110" aria-hidden="true"><g fill="none" stroke="#ffb48a" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"><rect x="42" y="22" width="36" height="66" rx="7" id="rph"/><path d="M20 74a44 44 0 0 0 34 31M100 46A44 44 0 0 0 66 15"/><path d="M42 108l13-3-5-12M78 12l-13 3 5 12"/></g></svg><h2>لف جوالك بالعرض</h2><p>اللعبة مرتبة للعب بالعرض.</p><button class="m-btn accent" id="rf">اقلبها بالعرض</button><br><button class="m-btn" id="rg">كمّل بالطول</button></div></div><div class="ov" id="chap" hidden>')
s('<div id="boss" hidden>','<div id="mg"></div><div id="kb2" aria-hidden="true"></div><div id="boss" hidden>')
s('<kbd>F H</kbd>أسئلة ومساعدة</span>','<kbd>F H</kbd>أسئلة ومساعدة</span><span><kbd>1 2 3 4</kbd>القدرات السحرية</span>')
h=re.sub(r'(<button data-a="[A-Z]") style="[^"]*"',r'\1',h)
open('index.html','w').write(h)

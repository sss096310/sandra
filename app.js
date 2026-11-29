(function(){
setTimeout(function(){var l=document.getElementById('loader');if(l)l.style.display='none'},6000);
var G=window.gsap, reduce=matchMedia('(prefers-reduced-motion:reduce)').matches, fine=matchMedia('(hover:hover) and (pointer:fine)').matches;
function $(i){return document.getElementById(i)}
/* зерно */
var c=document.createElement('canvas');c.width=c.height=160;var g=c.getContext('2d'),d=g.createImageData(160,160);
for(var i=0;i<d.data.length;i+=4){var v=Math.random()*255|0;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}
g.putImageData(d,0,0);document.querySelector('.grain').style.backgroundImage='url('+c.toDataURL()+')';
/* две Сандры */
var range=$('split'),stage=$('stage');function setX(v){v=+v;stage.style.setProperty('--x',v+'%');
 $('capHome').style.opacity=Math.max(0,Math.min(1,(v-28)/14));$('capScene').style.opacity=Math.max(0,Math.min(1,(72-v)/14))}
range.addEventListener('input',function(){range.dataset.touched=1;setX(range.value)});
/* свет свечи и пыль */
(function(){
 var cv=$('flame'),x=cv.getContext('2d'),W,H,D=Math.min(devicePixelRatio||1,1.5),P=[],mx,my,lx,ly,vis=true,last=-1e9,ease=.02;
 function size(){W=cv.width=cv.offsetWidth*D;H=cv.height=cv.offsetHeight*D;mx=lx=W*.5;my=ly=H*.45;P=[];var n=fine?150:60;
  for(var i=0;i<n;i++)P.push({x:Math.random()*W,y:Math.random()*H,r:(.5+Math.random()*1.8)*D,s:.12+Math.random()*.5,p:Math.random()*6.3})}
 size();addEventListener('resize',size);
 $('hero').addEventListener('pointermove',function(e){var r=cv.getBoundingClientRect();mx=(e.clientX-r.left)*D;my=(e.clientY-r.top)*D;last=performance.now()});
 new IntersectionObserver(function(e){vis=e[0].isIntersecting}).observe($('hero'));
 function loop(t){if(!reduce)requestAnimationFrame(loop);if(!vis)return;t/=1000;
  /* 5 секунд без движения (или без мышки): огонёк гуляет сам, как живой */
  var idle=performance.now()-last>5000;
  if(idle){mx=W*(.5+.27*Math.sin(t*.43)+.12*Math.sin(t*1.07+2)+.03*Math.sin(t*2.9));my=H*(.47+.19*Math.sin(t*.61+1)+.09*Math.sin(t*1.39)+.025*Math.sin(t*3.4))}
  ease+=((idle?.025:.06)-ease)*.03;lx+=(mx-lx)*ease;ly+=(my-ly)*ease;x.clearRect(0,0,W,H);
  var R=Math.min(W,H)*(.42+.015*Math.sin(t*9)+.01*Math.sin(t*23));
  var gr=x.createRadialGradient(lx,ly,0,lx,ly,R);gr.addColorStop(0,'rgba(255,196,110,.34)');gr.addColorStop(.35,'rgba(190,90,40,.14)');gr.addColorStop(1,'rgba(0,0,0,0)');
  x.fillStyle=gr;x.fillRect(0,0,W,H);
  for(var i=0;i<P.length;i++){var p=P[i];p.y-=p.s*D*.5;p.x+=Math.sin(t+p.p)*.25*D;if(p.y<-5){p.y=H+5;p.x=Math.random()*W}
   var k=Math.max(0,1-Math.hypot(p.x-lx,p.y-ly)/R);x.fillStyle='rgba(255,222,170,'+(.08+k*.85)+')';x.beginPath();x.arc(p.x,p.y,p.r*(1+k),0,6.29);x.fill()}
 }
 requestAnimationFrame(loop);
})();
/* имя на титуле: обе строки поднимаются по буквам, пером рисуется только завиток */
function writeName(){
 var L=[].filter.call(document.querySelectorAll('.hero .lock'),function(n){return getComputedStyle(n).display!=='none'})[0];
 var t=G.timeline(),q=function(s){return L.querySelectorAll(s)},spark=q('.spark')[0],mw=q('.mw')[0],mf=q('.mf')[0];
 var capsG=q('.caps')[0],clip=capsG.getAttribute('clip-path');
 var word=q('.mw .lt'),wclip=mw.getAttribute('clip-path');
 /* SANDRA и Raduan поднимаются одинаково, буква за буквой */
 t.fromTo(q('.caps .lt'),{y:640,opacity:0},{y:0,opacity:1,duration:1.35,stagger:.085,ease:'expo.out'},0);
 t.add(function(){capsG.removeAttribute('clip-path')},1.9);
 mw.removeAttribute('clip-path');var wb=mw.getBBox();mw.setAttribute('clip-path',wclip);
 t.fromTo(word,{y:wb.height+60,opacity:0},{y:0,opacity:1,duration:1.35,stagger:.085,ease:'expo.out'},.5);
 t.add(function(){mw.removeAttribute('clip-path')},2.35);
 var at=1.6;
 /* завиток растёт из буквы R: пауза, потом медленный росчерк с горящим следом */
 var line=q('.pen-f')[0],tr=q('.trail')[0],len=line.getTotalLength(),tail=300,go=at+.4,dur=2.6,m={v:0};
 /* линия из двух частей, чтобы на пересечении петли ничего не появлялось раньше пера */
 var pa=q('.pen-a')[0],pb=q('.pen-b')[0],la=pa.getTotalLength(),lb=pb.getTotalLength();
 function dash(p,n,done){p.style.strokeDasharray=n+' '+(n+200);p.style.strokeDashoffset=done>0?n-Math.min(n,done):n+100}
 function reveal(v){var x=v*(la+lb);dash(pa,la,x);dash(pb,lb,x-la)}
 reveal(0);
 tr.style.strokeDasharray=tail+' '+(len+tail+200);tr.style.strokeDashoffset=tail+100;
 var root=line.getPointAtLength(0);
 t.to(spark,{attr:{opacity:1},duration:.25},at+.1);
 t.set(spark,{attr:{transform:'translate('+root.x+' '+root.y+')'}},at+.1);
 t.fromTo(spark.children,{scale:.3,transformOrigin:'50% 50%'},{scale:1.9,duration:.3,ease:'power2.out',immediateRender:false},at+.1);
 t.to(tr,{opacity:1,duration:.15},go);
 t.to(m,{v:1,duration:dur,ease:'power2.inOut',onUpdate:function(){
  var v=m.v;reveal(v);
  tr.style.strokeDashoffset=v>0?tail-len*v:tail+100;
  if(v>0&&v<1){var pt=line.getPointAtLength(len*v);spark.setAttribute('transform','translate('+pt.x+' '+pt.y+')')}}},go);
 /* след догоняет конец линии и гаснет */
 var o={v:0};
 t.to(o,{v:1,duration:.7,ease:'power2.out',onUpdate:function(){if(o.v>0)tr.style.strokeDashoffset=tail-len-tail*o.v}},go+dur);
 t.to(spark,{attr:{opacity:0},duration:.6},go+dur);
 t.add(function(){[].forEach.call(mf.children,function(g){g.removeAttribute('mask')})},go+dur+.1);
 return t;
}
document.querySelectorAll('[data-split]').forEach(function(n){n.setAttribute('aria-label',n.textContent);n.innerHTML=n.textContent.split('').map(function(c){return '<span class="ch" aria-hidden="true"><i>'+c+'</i></span>'}).join('')});
var lead=$('lead');lead.innerHTML=lead.textContent.split(' ').map(function(w){return '<span class="w">'+w+'</span>'}).join(' ');
var hw=$('hwrap');
if(!G||!window.ScrollTrigger||reduce){$('loader').remove();hw.className+=' swipe';document.querySelectorAll('.lead .w').forEach(function(w){w.style.opacity=1});return}
G.registerPlugin(ScrollTrigger);
var n={v:0};
G.timeline().to(n,{v:100,duration:1.3,ease:'power2.inOut',onUpdate:function(){$('lnum').textContent=Math.round(n.v)}})
 .to('#loader',{clipPath:'inset(0 0 100% 0)',duration:.9,ease:'expo.inOut',onComplete:function(){$('loader').remove()}})
 .add(writeName(),'-=.45')
 .from('.hfoot p',{y:24,opacity:0,duration:.7,stagger:.1},'-=1.8');
G.to('#progress',{scaleX:1,ease:'none',scrollTrigger:{start:0,end:'max',scrub:.3}});
G.to('#disc',{scale:1.7,opacity:.12,ease:'none',scrollTrigger:{trigger:'#hero',start:'top top',end:'bottom top',scrub:true}});
G.to('.hero h1',{yPercent:-12,ease:'none',scrollTrigger:{trigger:'#hero',start:'top top',end:'bottom top',scrub:true}});
G.to('.lead .w',{opacity:1,stagger:.1,ease:'none',scrollTrigger:{trigger:'#lead',start:'top 80%',end:'bottom 45%',scrub:true}});
G.from('#pline',{scaleX:0,ease:'none',scrollTrigger:{trigger:'.path',start:'top 85%',end:'top 35%',scrub:true}});
G.from('#rline',{scaleY:0,ease:'none',scrollTrigger:{trigger:'.road',start:'top 70%',end:'bottom 60%',scrub:true}});
var demo={v:50};G.timeline({scrollTrigger:{trigger:'#two',start:'top 45%',once:true}}).to(demo,{v:72,duration:.9,ease:'power2.inOut',onUpdate:u}).to(demo,{v:28,duration:1.3,ease:'power2.inOut',onUpdate:u}).to(demo,{v:50,duration:.9,ease:'power2.inOut',onUpdate:u});
function u(){if(!range.dataset.touched){setX(demo.v);range.value=demo.v}}
var mm=G.matchMedia();
mm.add('(min-width:861px) and (pointer:fine)',function(){var tr=$('htrack');
 G.to(tr,{x:function(){return -(tr.scrollWidth-innerWidth)},ease:'none',scrollTrigger:{trigger:hw,start:'top top',end:function(){return '+='+(tr.scrollWidth-innerWidth)},pin:true,scrub:.6,invalidateOnRefresh:true}})});
mm.add('(max-width:860px), (pointer:coarse)',function(){hw.classList.add('swipe');return function(){hw.classList.remove('swipe')}});
document.querySelectorAll('.rv').forEach(function(el){G.from(el,{y:44,opacity:0,duration:.9,ease:'power3.out',scrollTrigger:{trigger:el,start:'top 92%',once:true}})});
G.from('.end .ch>i',{yPercent:110,stagger:.05,duration:1,ease:'expo.out',scrollTrigger:{trigger:'.end',start:'top 55%'}});
addEventListener('load',function(){ScrollTrigger.refresh()});
document.fonts&&document.fonts.ready.then(function(){ScrollTrigger.refresh()});
})();

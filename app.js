(function(){
var G=window.gsap, reduce=matchMedia('(prefers-reduced-motion:reduce)').matches, fine=matchMedia('(hover:hover) and (pointer:fine)').matches;
function $(i){return document.getElementById(i)}
/* зерно */
var c=document.createElement('canvas');c.width=c.height=160;var g=c.getContext('2d'),d=g.createImageData(160,160);
for(var i=0;i<d.data.length;i+=4){var v=Math.random()*255|0;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}
g.putImageData(d,0,0);document.querySelector('.grain').style.backgroundImage='url('+c.toDataURL()+')';
/* две Сандры */
var range=$('split'),stage=$('stage');function setX(v){stage.style.setProperty('--x',v+'%')}
range.addEventListener('input',function(){range.dataset.touched=1;setX(range.value)});
/* свет свечи и пыль */
(function(){
 var cv=$('flame'),x=cv.getContext('2d'),W,H,D=Math.min(devicePixelRatio||1,1.5),P=[],mx,my,lx,ly,vis=true,moved=false;
 function size(){W=cv.width=cv.offsetWidth*D;H=cv.height=cv.offsetHeight*D;mx=lx=W*.5;my=ly=H*.45;P=[];var n=fine?150:60;
  for(var i=0;i<n;i++)P.push({x:Math.random()*W,y:Math.random()*H,r:(.5+Math.random()*1.8)*D,s:.12+Math.random()*.5,p:Math.random()*6.3})}
 size();addEventListener('resize',size);
 $('hero').addEventListener('pointermove',function(e){var r=cv.getBoundingClientRect();mx=(e.clientX-r.left)*D;my=(e.clientY-r.top)*D;moved=true});
 new IntersectionObserver(function(e){vis=e[0].isIntersecting}).observe($('hero'));
 function loop(t){if(!reduce)requestAnimationFrame(loop);if(!vis)return;t/=1000;
  if(!moved){mx=W*(.5+.28*Math.sin(t*.35));my=H*(.45+.18*Math.cos(t*.5))}
  lx+=(mx-lx)*.06;ly+=(my-ly)*.06;x.clearRect(0,0,W,H);
  var R=Math.min(W,H)*(.42+.015*Math.sin(t*9)+.01*Math.sin(t*23));
  var gr=x.createRadialGradient(lx,ly,0,lx,ly,R);gr.addColorStop(0,'rgba(255,196,110,.34)');gr.addColorStop(.35,'rgba(190,90,40,.14)');gr.addColorStop(1,'rgba(0,0,0,0)');
  x.fillStyle=gr;x.fillRect(0,0,W,H);
  for(var i=0;i<P.length;i++){var p=P[i];p.y-=p.s*D*.5;p.x+=Math.sin(t+p.p)*.25*D;if(p.y<-5){p.y=H+5;p.x=Math.random()*W}
   var k=Math.max(0,1-Math.hypot(p.x-lx,p.y-ly)/R);x.fillStyle='rgba(255,222,170,'+(.08+k*.85)+')';x.beginPath();x.arc(p.x,p.y,p.r*(1+k),0,6.29);x.fill()}
 }
 requestAnimationFrame(loop);
})();
/* курсор */
if(fine){var cur=$('cursor');var tx=0,ty=0,cx=0,cy=0;addEventListener('pointermove',function(e){tx=e.clientX;ty=e.clientY;cur.style.opacity=1});
 (function l(){requestAnimationFrame(l);cx+=(tx-cx)*.2;cy+=(ty-cy)*.2;cur.style.transform='translate('+cx+'px,'+cy+'px) translate(-50%,-50%)'})();
 document.querySelectorAll('a,.shot,.look,.askg>div').forEach(function(el){el.addEventListener('pointerenter',function(){cur.classList.add('big')});el.addEventListener('pointerleave',function(){cur.classList.remove('big')})})}
document.querySelectorAll('[data-split]').forEach(function(n){n.setAttribute('aria-label',n.textContent);n.innerHTML=n.textContent.split('').map(function(c){return '<span class="ch" aria-hidden="true"><i>'+c+'</i></span>'}).join('')});
var lead=$('lead');lead.innerHTML=lead.textContent.split(' ').map(function(w){return '<span class="w">'+w+'</span>'}).join(' ');
var hw=$('hwrap');
if(!G||!window.ScrollTrigger||reduce){$('loader').remove();hw.className+=' swipe';document.querySelectorAll('.lead .w').forEach(function(w){w.style.opacity=1});return}
G.registerPlugin(ScrollTrigger);
var n={v:0};
G.timeline().to(n,{v:100,duration:1.3,ease:'power2.inOut',onUpdate:function(){$('lnum').textContent=Math.round(n.v)}})
 .to('#loader',{clipPath:'inset(0 0 100% 0)',duration:.9,ease:'expo.inOut',onComplete:function(){$('loader').remove()}})
 .from('.hero .ch>i',{yPercent:110,duration:1.1,stagger:.04,ease:'expo.out'},'-=.45')
 .from('.hfoot p',{y:24,opacity:0,duration:.7,stagger:.1},'-=.6');
G.to('#progress',{scaleX:1,ease:'none',scrollTrigger:{start:0,end:'max',scrub:.3}});
G.to('#disc',{scale:1.7,opacity:.12,ease:'none',scrollTrigger:{trigger:'#hero',start:'top top',end:'bottom top',scrub:true}});
G.to('.hero h1>span:first-child',{xPercent:-9,ease:'none',scrollTrigger:{trigger:'#hero',start:'top top',end:'bottom top',scrub:true}});
G.to('.hero h1>span:last-child',{xPercent:9,ease:'none',scrollTrigger:{trigger:'#hero',start:'top top',end:'bottom top',scrub:true}});
G.to('.lead .w',{opacity:1,stagger:.1,ease:'none',scrollTrigger:{trigger:'#lead',start:'top 80%',end:'bottom 45%',scrub:true}});
G.from('#pline',{scaleX:0,ease:'none',scrollTrigger:{trigger:'.path',start:'top 85%',end:'top 35%',scrub:true}});
G.from('#rline',{scaleY:0,ease:'none',scrollTrigger:{trigger:'.road',start:'top 70%',end:'bottom 60%',scrub:true}});
G.to('#tick',{xPercent:-40,ease:'none',scrollTrigger:{trigger:'.tick',start:'top bottom',end:'bottom top',scrub:.5}});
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

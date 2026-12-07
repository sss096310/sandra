bwm=open('/tmp/plan/bwm.svg').read().replace('class="bwm"','class="mark"')
fonts=open('../style.css').read().split('\n')[:6]
fonts='\n'.join(l.replace('url(assets/','url(../assets/') for l in fonts if l.startswith('@font-face'))

G='<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs>'
f1=f'''<svg viewBox="0 0 90 160" preserveAspectRatio="xMidYMid slice">{G.format(i="g1",a="#1b1210",b="#3a1a14")}<rect width="90" height="160" fill="url(#g1)"/>
<g fill="#ece4d6"><rect x="34" y="52" width="22" height="40" rx="5" fill="#2a1f1b" stroke="#c99a4b" stroke-width="1"/><circle cx="45" cy="64" r="6" fill="none" stroke="#c99a4b" stroke-width="1"/><rect x="40" y="76" width="10" height="2" fill="#c99a4b"/><rect x="40" y="81" width="10" height="2" fill="#c99a4b" opacity=".6"/></g>
<g stroke="#c99a4b" stroke-width="1.2" stroke-linecap="round" opacity=".9"><path d="M6 120h8M18 114v12M22 108v24M26 117v6M30 111v18M34 104v32M38 114v12M42 110v20"/></g>
<g stroke="#ece4d6" stroke-width="1.4" stroke-linecap="round"><path d="M50 120h6M60 106v28M64 98v44M68 108v24M72 94v52M76 104v32M80 112v16M84 118v4"/></g>
<path d="M45 108v-10" stroke="#c99a4b" stroke-width=".6" stroke-dasharray="1.5 2"/></svg>'''
f2=f'''<svg viewBox="0 0 90 160" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id="a2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7d5a3a"/><stop offset="1" stop-color="#4a3226"/></linearGradient><linearGradient id="b2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0e0808"/><stop offset="1" stop-color="#5a0f1f"/></linearGradient></defs>
<rect width="90" height="160" fill="url(#a2)"/><path d="M90 0v160H18L58 0z" fill="url(#b2)"/>
<circle cx="20" cy="40" r="18" fill="#e8b36a" opacity=".35"/><circle cx="20" cy="40" r="7" fill="#f3d9a8" opacity=".9"/>
<g fill="none" stroke="#ece4d6" stroke-width="1.4"><circle cx="30" cy="78" r="9"/><path d="M21 90c-6 14-4 34-4 54M39 90c6 14 4 34 4 54"/></g>
<g fill="none" stroke="#d9c7b4" stroke-width="1.4"><circle cx="66" cy="78" r="9"/><path d="M57 90l-6 54M75 90l6 54"/></g>
<path d="M44 12v136" stroke="#ece4d6" stroke-width=".5" stroke-dasharray="2 2" opacity=".5"/></svg>'''
f3=f'''<svg viewBox="0 0 90 160" preserveAspectRatio="xMidYMid slice">{G.format(i="g3",a="#241613",b="#0d0807")}<rect width="90" height="160" fill="url(#g3)"/>
<ellipse cx="45" cy="70" rx="30" ry="42" fill="#12100f" stroke="#c99a4b" stroke-width="2"/><ellipse cx="45" cy="70" rx="25" ry="37" fill="#2a2523"/>
<g fill="none" stroke="#ece4d6" stroke-width="1.6" stroke-linecap="round"><path d="M45 52c-12 0-14 14-10 22s-2 12 4 14"/><path d="M30 60c-8 6-6 20 0 30"/></g>
<g fill="none" stroke="#ece4d6" stroke-width="1.8" stroke-linecap="round" opacity=".95"><path d="M52 50c10 4 16 14 14 28s-10 20-8 30"/><path d="M60 58c6 8 4 20-2 26"/><path d="M36 54c-10 6-14 20-10 34s8 20 2 32"/></g>
<rect x="36" y="124" width="2" height="22" fill="#c99a4b"/><circle cx="37" cy="121" r="3" fill="#f3d9a8"/><circle cx="37" cy="121" r="10" fill="#f3d9a8" opacity=".2"/></svg>'''
f4=f'''<svg viewBox="0 0 90 160" preserveAspectRatio="xMidYMid slice">{G.format(i="g4",a="#0a1018",b="#2a1a2c")}<rect width="90" height="160" fill="url(#g4)"/>
<g opacity=".95"><circle cx="12" cy="30" r="5" fill="#e8b36a" opacity=".5"/><circle cx="30" cy="22" r="3" fill="#f3d9a8" opacity=".6"/><circle cx="68" cy="26" r="6" fill="#e8b36a" opacity=".45"/><circle cx="80" cy="44" r="3" fill="#f3d9a8" opacity=".6"/><circle cx="52" cy="40" r="4" fill="#d98c5a" opacity=".5"/></g>
<path d="M20 160L40 70h10l20 90z" fill="#120d12"/><path d="M45 70v90" stroke="#c99a4b" stroke-width=".5" stroke-dasharray="3 3"/>
<g fill="#ece4d6"><circle cx="45" cy="86" r="5"/><path d="M38 128c0-24 2-34 7-34s7 10 7 34z"/></g>
<path d="M39 82a7 7 0 0114 0" fill="none" stroke="#c99a4b" stroke-width="1.6"/><g fill="#c99a4b"><circle cx="39" cy="86" r="2.2"/><circle cx="53" cy="86" r="2.2"/></g>
<g fill="#fff" opacity=".7"><circle cx="8" cy="100" r=".7"/><circle cx="70" cy="120" r=".7"/><circle cx="24" cy="140" r=".7"/><circle cx="76" cy="90" r=".7"/><circle cx="14" cy="64" r=".7"/></g></svg>'''
f5=f'''<svg viewBox="0 0 90 160" preserveAspectRatio="xMidYMid slice"><defs><radialGradient id="g5" cx=".5" cy=".42" r=".7"><stop offset="0" stop-color="#5a3a2c"/><stop offset="1" stop-color="#0d0807"/></radialGradient></defs><rect width="90" height="160" fill="url(#g5)"/>
<g fill="none" stroke="#ece4d6" stroke-width="1.4" stroke-linecap="round"><path d="M12 66c10-10 22-10 32 0M46 66c10-10 22-10 32 0" opacity=".9"/><path d="M14 76c10 8 20 8 28 0M48 76c8 8 18 8 28 0"/></g>
<g fill="#c99a4b"><circle cx="28" cy="74" r="4"/><circle cx="62" cy="74" r="4"/></g><g fill="#0d0807"><circle cx="28" cy="74" r="1.8"/><circle cx="62" cy="74" r="1.8"/></g>
<path d="M30 112c10 6 20 6 30 0" fill="none" stroke="#ece4d6" stroke-width="1.6" stroke-linecap="round"/><path d="M45 84v18" stroke="#ece4d6" stroke-width="1" opacity=".5"/>
<g stroke="#c99a4b" stroke-width="1" stroke-linecap="round"><path d="M6 138h78" opacity=".4"/><path d="M6 138h30" stroke-width="2.2"/></g></svg>'''

I=lambda f:f'<img src="../img/{f}.jpg" alt="" loading="lazy">'
def frame(n,img,cap,hook,desc,t,room):
    return f'''<article class="clip rv"><div class="ph">{I(img)}<span class="num">0{n}</span><span class="dur">{t}</span></div><p class="room">{room}</p><h3>{cap}</h3><p class="hook">{hook}</p><p>{desc}</p></article>'''
clips=''.join([
 frame(1,'c_light_5','Диктофон','Сырой мотив, склейка, готовая песня','Лежит на кровати с телефоном. Звучит мотив с диктофона, склейка, и тот же мотив играет в готовой песне.','от 15 до 20 секунд','Зона кровати'),
 frame(2,'c_light_0','Дом и сцена','Одна строчка, два мира','Пижама и плед на диване. На следующей доле она в сценическом образе, в том же кадре. Меняются свет и она сама.','от 10 до 15 секунд','Диван'),
 frame(3,'c_light_3','Зеркало','Распускает кудри под припев','Сидит у туалетного столика, смотрит на идеальную укладку. На припеве распускает свои кудри.','от 10 до 15 секунд','Зеркало'),
 frame(4,'c_light_4','Проход','Только она и припев','Идёт по проходу между дверями и зеркалами в наушниках. Тёплый свет, шаг и припев.','от 15 до 20 секунд','Проход с дверями'),
 frame(5,'c_beauty_0','Крупный план','Один дубль, без монтажа','Поёт самую уязвимую строчку и держит взгляд. Монтажа нет, кадр держится на лице и голосе.','от 10 до 15 секунд','У окна'),
])

def look(n,name,tag,bg,pal,rows,test,art):
    sw=''.join(f'<i style="background:{c}"></i>' for c in pal)
    rr=''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k,v in rows)
    return f'''<article class="look rv" style="--lb:{bg}"><div class="lart">{art}</div><div class="lbody"><span class="tag">{n} · {tag}</span><h3>{name}</h3><div class="sw">{sw}</div><dl>{rr}</dl><p class="test"><b>Что проверяем</b>{test}</p></div></article>'''

cake='''<svg viewBox="0 0 200 240"><defs><linearGradient id="ck" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4eee4"/><stop offset="1" stop-color="#d8cdbd"/></linearGradient></defs><rect x="20" y="196" width="160" height="6" rx="3" fill="#3a2a22"/><rect x="50" y="130" width="100" height="66" rx="6" fill="url(#ck)"/><rect x="62" y="86" width="76" height="44" rx="6" fill="url(#ck)"/><rect x="74" y="50" width="52" height="36" rx="6" fill="url(#ck)"/><g fill="none" stroke="#c9b9a4" stroke-width="2"><path d="M52 150c8 10 14 10 22 0s14 10 22 0 14 10 22 0 14 10 22 0"/><path d="M64 104c8 8 12 8 19 0s12 8 19 0 12 8 19 0"/></g><g fill="#c99a4b"><circle cx="100" cy="44" r="3"/></g><path d="M100 44v-8" stroke="#c99a4b" stroke-width="2"/><path d="M106 150l20 24-14 4z" fill="#0c0807" opacity=".35"/><path d="M60 196c10-10 20-8 30 0" fill="none" stroke="#ece4d6" stroke-width="2" opacity=".6"/></svg>'''
coat='''<svg viewBox="0 0 200 240"><defs><linearGradient id="lc" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#050404"/><stop offset=".5" stop-color="#2a2321"/><stop offset="1" stop-color="#080606"/></linearGradient></defs><path d="M70 30l30 14 30-14 36 40-10 160H44L34 70z" fill="url(#lc)" stroke="#c99a4b" stroke-width="1"/><path d="M100 44v186" stroke="#6a1d2b" stroke-width="2"/><path d="M80 80c10 16 30 16 40 0" fill="none" stroke="#3b312d" stroke-width="2"/><g fill="#c99a4b"><circle cx="106" cy="110" r="2.5"/><circle cx="106" cy="140" r="2.5"/><circle cx="106" cy="170" r="2.5"/></g><path d="M52 90l4 130M148 90l-4 130" stroke="#3b312d" stroke-width="1.5"/></svg>'''
home='''<svg viewBox="0 0 200 240"><rect x="30" y="170" width="140" height="40" rx="10" fill="#7b5b3c"/><g stroke="#4a3426" stroke-width="2" opacity=".7"><path d="M60 170v40M90 170v40M120 170v40M150 170v40M30 190h140"/></g><rect x="92" y="60" width="16" height="10" fill="#c99a4b"/><path d="M82 112l10-42h16l10 42z" fill="#e8b36a"/><circle cx="100" cy="100" r="46" fill="#f3d9a8" opacity=".18"/><rect x="98" y="112" width="4" height="58" fill="#3a2a22"/><ellipse cx="100" cy="172" rx="20" ry="5" fill="#3a2a22"/><g fill="#c99a4b"><circle cx="150" cy="60" r="8"/><path d="M150 40v-6M150 86v6M130 60h-6M170 60h6M136 46l-4-4M164 46l4-4M136 74l-4 4M164 74l4 4" stroke="#c99a4b" stroke-width="2"/></g></svg>'''
looks=''.join([
 look('01','Прощание','первый этаж','linear-gradient(160deg,#2a2220,#12100f)',['#f4eee4','#d8cdbd','#8d857c','#5a5149'],
  [('В кадре','Белое с кружевом, свои кудри. Накрытый стол и высокий белый торт, который она спокойно ломает.'),('Где в локации','Зона стола: накрытый стол, высокий белый торт'),('Свет','Тёплые лампы и свечи'),('Деталь не по правилам','Торт без свадебных фигурок, чтобы кадр читался как конец старой роли')],
  'Первый этаж. Видно ли, что хорошая девочка закончилась.',I('c_black_5')+I('c_white_1')+I('c_fun_1')),
 look('02','Сила','сценическая Сандра','linear-gradient(160deg,#2a0f16,#0a0606)',['#0c0807','#3b312d','#6a1d2b','#c99a4b'],
  [('В кадре','Длинная чёрная кожа или мех, сапоги, дымный взгляд.'),('Где в локации','Проход с деревянными дверями и зеркалом'),('Свет','Ночь, прямая вспышка'),('Акцент','Один на образ: бордовый')],
  'Сценическая Сандра. Работает ли сила в короткой вертикали.',I('c_black_4')+I('c_black_2')+I('c_fur_4')),
 look('03','Дом с характером','домашняя Сандра','linear-gradient(160deg,#35261b,#120d0a)',['#e8dccb','#c99a4b','#7b5b3c','#4a3426'],
  [('В кадре','Пижама или рубашка, плед, тёплая лампа.'),('Где в локации','Кровать и диван'),('Деталь не по правилам','Одна нелепая роскошная вещь в обычной комнате'),('Тон','Уют и самоирония')],
  'Домашняя Сандра и самоирония. Остаётся ли образ живым без сцены.',I('c_light_1')+I('c_fun_5')+I('c_white_0')),
])

html=f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Сандра Радуан. Съёмка сниппетов</title>
<style>
{fonts}
:root{{--bg:#0c0807;--cream:#ece4d6;--wine:#541521;--red:#a11f25;--gold:#c99a4b;--dim:#9b8c80;--line:#2c211d;--pad:clamp(18px,4vw,64px);--serif:'Prata',Georgia,serif;--sans:'Manrope',system-ui,sans-serif}}
*{{box-sizing:border-box;margin:0;padding:0}}html{{scroll-behavior:smooth}}
body{{background:var(--bg);color:var(--cream);font:400 clamp(15px,1.15vw,18px)/1.6 var(--sans);overflow-x:hidden;-webkit-font-smoothing:antialiased}}
body::after{{content:'';position:fixed;inset:0;pointer-events:none;opacity:.06;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence baseFrequency='.9' numOctaves='2'/%3E%3C/filter%3E%3Crect width='160' height='160' filter='url(%23n)'/%3E%3C/svg%3E");z-index:50}}
a{{color:inherit}}h1,h2,h3{{font-family:var(--serif);font-weight:400;line-height:1.08}}
.nav{{position:fixed;top:0;left:0;right:0;z-index:20;display:flex;justify-content:space-between;align-items:center;padding:14px var(--pad);background:linear-gradient(#0c0807f2,#0c080700)}}
.nav .mark{{height:52px;width:auto;color:var(--cream)}}.nav span{{font-size:11px;letter-spacing:.22em;text-transform:uppercase;color:var(--dim)}}
.hero{{min-height:100vh;display:grid;place-items:center;text-align:center;padding:110px var(--pad) 70px;position:relative;overflow:hidden}}
.glow{{position:absolute;width:min(90vw,820px);aspect-ratio:1;border-radius:50%;background:radial-gradient(circle,#a5521f 0,#541521 42%,#0c080700 70%);filter:blur(30px);opacity:.75;animation:fl 14s ease-in-out infinite alternate}}
@keyframes fl{{to{{transform:translate(6%,-4%) scale(1.08);opacity:.6}}}}
.hero .in{{position:relative}}.hero .mark{{width:min(86vw,720px);height:auto;color:var(--cream);filter:drop-shadow(0 0 22px #ffe2b038)}}
.eyebrow{{font-size:12px;letter-spacing:.3em;text-transform:uppercase;color:var(--gold);margin:34px 0 14px}}
.hero h1{{font-size:clamp(28px,4.6vw,64px);max-width:16ch;margin:0 auto}}.hero p.s{{max-width:46ch;margin:22px auto 0;color:#cfc3b3}}
.scroll{{position:absolute;bottom:26px;left:50%;font-size:11px;letter-spacing:.3em;text-transform:uppercase;color:var(--dim);transform:translateX(-50%)}}
section{{padding:clamp(70px,11vw,160px) var(--pad);position:relative}}.wrap{{max-width:1240px;margin:0 auto}}
.kick{{font-size:12px;letter-spacing:.3em;text-transform:uppercase;color:var(--gold);margin-bottom:18px}}
h2{{font-size:clamp(30px,4.6vw,66px);max-width:18ch}}.lead{{max-width:56ch;margin-top:22px;color:#cfc3b3}}
.idea{{background:linear-gradient(#0c0807,#160d0b)}}.idea blockquote{{font-family:var(--serif);font-size:clamp(26px,4vw,56px);line-height:1.15;max-width:20ch;margin-top:30px}}
.facts{{display:grid;grid-template-columns:repeat(3,1fr);gap:1px;background:var(--line);margin-top:56px;border:1px solid var(--line)}}
.facts div{{background:var(--bg);padding:26px}}.facts b{{display:block;font-family:var(--serif);font-weight:400;font-size:clamp(28px,3.4vw,48px);color:var(--gold)}}.facts span{{color:#cfc3b3;font-size:14px}}
.clips{{display:grid;grid-template-columns:repeat(5,1fr);gap:clamp(12px,1.6vw,24px);margin-top:56px}}
.clip .ph{{position:relative;aspect-ratio:9/16;border-radius:14px;overflow:hidden;border:1px solid var(--line);background:#120d0b}}.clip .ph svg{{width:100%;height:100%;display:block}}
.num{{position:absolute;top:10px;left:12px;font-family:var(--serif);font-size:22px;color:var(--cream);text-shadow:0 1px 8px #000}}.dur{{position:absolute;bottom:10px;left:10px;right:10px;font-size:10px;letter-spacing:.12em;text-transform:uppercase;color:var(--cream);background:#0c0807b8;padding:5px 8px;border-radius:20px;text-align:center}}
.clip h3{{font-size:20px;margin:16px 0 6px}}.hook{{color:var(--gold);font-size:13px;margin-bottom:8px}}.clip p:last-child{{font-size:14px;color:#cfc3b3;line-height:1.5}}
.looks{{display:grid;gap:clamp(22px,3vw,40px);margin-top:56px}}
.look{{display:grid;grid-template-columns:minmax(220px,.8fr) 1.4fr;border-radius:18px;overflow:hidden;border:1px solid var(--line);background:var(--lb)}}
.lart{{display:grid;place-items:center;padding:30px;background:#0c080755}}.lart svg{{width:min(100%,260px);height:auto}}
.lbody{{padding:clamp(24px,3vw,44px)}}.tag{{font-size:11px;letter-spacing:.24em;text-transform:uppercase;color:var(--gold)}}.lbody h3{{font-size:clamp(28px,3.4vw,46px);margin:10px 0 18px}}
.sw{{display:flex;gap:8px;margin-bottom:22px}}.sw i{{width:38px;height:38px;border-radius:50%;border:1px solid #ffffff30}}
dl>div{{display:grid;grid-template-columns:150px 1fr;gap:14px;padding:11px 0;border-top:1px solid #ffffff1a}}dt{{font-size:11px;letter-spacing:.18em;text-transform:uppercase;color:var(--dim);padding-top:3px}}dd{{color:#e2d8c9}}
.test{{margin-top:18px;padding:14px 18px;border-left:2px solid var(--gold);background:#0c080766;color:#e2d8c9}}.test b{{display:block;font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:var(--gold);margin-bottom:4px;font-weight:600}}
.two{{background:#120b09}}.split{{display:grid;grid-template-columns:1fr 1fr;margin-top:56px;border-radius:18px;overflow:hidden;border:1px solid var(--line)}}
.split>div{{padding:clamp(26px,4vw,56px);min-height:320px}}.split .h{{background:linear-gradient(160deg,#7b5b3c,#3b2a1e)}}.split .s{{background:linear-gradient(160deg,#0c0807,#5a0f1f)}}
.split h3{{font-size:clamp(28px,3.2vw,44px);margin-bottom:16px}}.split li{{list-style:none;padding:9px 0;border-top:1px solid #ffffff22}}
.vibe{{display:grid;grid-template-columns:repeat(2,1fr);gap:1px;background:var(--line);margin-top:56px;border:1px solid var(--line)}}.vibe div{{background:var(--bg);padding:28px}}.vibe small{{display:block;font-size:11px;letter-spacing:.22em;text-transform:uppercase;color:var(--gold);margin-bottom:10px}}
.pal{{display:flex;gap:10px;margin-top:14px;flex-wrap:wrap}}.pal i{{width:54px;height:54px;border-radius:50%;border:1px solid #ffffff2a}}
.why{{background:linear-gradient(#0c0807,#160d0b)}}.why ul{{list-style:none;margin-top:44px;display:grid;gap:1px;background:var(--line);border:1px solid var(--line)}}.why li{{background:var(--bg);padding:24px 28px;display:grid;grid-template-columns:1fr auto;gap:20px}}.why li a{{color:var(--gold);font-size:13px;white-space:nowrap}}
.out{{display:grid;grid-template-columns:repeat(4,1fr);gap:clamp(14px,2vw,28px);margin-top:56px}}.out div{{border-top:1px solid var(--gold);padding-top:18px}}.out b{{font-family:var(--serif);font-weight:400;font-size:clamp(34px,4vw,56px);color:var(--gold);display:block}}.out span{{color:#cfc3b3;font-size:14px}}
.metrics{{display:flex;flex-wrap:wrap;gap:10px;margin-top:34px}}.metrics span{{border:1px solid var(--line);padding:9px 18px;border-radius:30px;font-size:14px;color:#e2d8c9}}
.end{{text-align:center;background:radial-gradient(circle at 50% 120%,#541521,#0c0807 60%)}}.end h2{{margin:0 auto}}.end a.btn{{display:inline-block;margin-top:34px;border:1px solid var(--gold);padding:15px 34px;border-radius:40px;text-decoration:none;letter-spacing:.14em;text-transform:uppercase;font-size:13px}}
.fine{{font-size:12px;color:var(--dim);max-width:70ch;margin:30px auto 0}}
footer{{padding:30px var(--pad);border-top:1px solid var(--line);font-size:12px;color:var(--dim);display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap}}
.clip .ph img{{width:100%;height:100%;object-fit:cover;display:block}}.room{{font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:var(--dim);margin:16px 0 0}}.clip h3{{margin-top:6px}}
.lart{{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:6px;padding:10px}}.lart img{{width:100%;height:100%;object-fit:cover;border-radius:10px;min-height:150px}}.lart img:first-child{{grid-row:span 2}}
.rooms{{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(10px,1.4vw,20px);margin-top:48px}}.rooms figure{{position:relative;border-radius:14px;overflow:hidden;aspect-ratio:3/4;border:1px solid var(--line)}}.rooms img{{width:100%;height:100%;object-fit:cover;display:block}}
.rooms figcaption{{position:absolute;left:0;right:0;bottom:0;padding:44px 16px 14px;background:linear-gradient(#0c080700,#0c0807ee);font-size:13px;color:#e2d8c9}}.rooms b{{display:block;font-family:var(--serif);font-weight:400;font-size:20px;color:var(--cream);margin-bottom:2px}}
.need{{list-style:none;display:flex;flex-wrap:wrap;gap:10px;margin-top:34px}}.need li{{border:1px solid var(--line);padding:9px 18px;border-radius:30px;font-size:14px;color:#e2d8c9}}.cap{{font-size:12px;color:var(--dim);margin-top:22px}}
.mood{{columns:5;column-gap:10px;margin-top:48px}}.mood img{{width:100%;display:block;border-radius:10px;margin-bottom:10px;break-inside:avoid}}
.mo{{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:clamp(12px,1.6vw,24px);margin-top:44px}}.mo figure{{border-radius:14px;overflow:hidden;border:1px solid var(--line);background:#000}}.mo img{{width:100%;display:block}}.mo figcaption{{padding:12px 16px;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--dim)}}
.rv{{opacity:0;transform:translateY(34px)}}
@media(max-width:1000px){{.mood{{columns:3}}.rooms{{grid-template-columns:1fr 1fr}}.lart{{grid-template-columns:1fr 1fr 1fr;grid-template-rows:auto}}.lart img:first-child{{grid-row:auto}}.lart img{{min-height:120px;aspect-ratio:3/4}}.clips{{grid-template-columns:repeat(2,1fr)}}.out{{grid-template-columns:1fr 1fr}}.facts{{grid-template-columns:1fr}}.look{{grid-template-columns:1fr}}}}
@media(max-width:700px){{.mood{{columns:2}}.split,.vibe{{grid-template-columns:1fr}}dl>div{{grid-template-columns:1fr;gap:2px}}.why li{{grid-template-columns:1fr;gap:8px}}.nav .mark{{height:44px}}.nav span{{display:none}}}}
@media(prefers-reduced-motion:reduce){{.rv{{opacity:1;transform:none}}.glow{{animation:none}}}}
</style></head><body>
<header class="nav">{bwm}<span>Съёмка · декабрь 2026</span></header>
<main>
<section class="hero"><div class="glow"></div><div class="in">{bwm}<p class="eyebrow">Визуальный тест · декабрь 2026</p><h1>Три образа. Пять роликов. Один вопрос к зрителю.</h1><p class="s">Снимаем короткие вертикальные сниппеты, которые покажут лейблу, как Сандра выглядит, звучит и держит кадр.</p></div><div class="scroll">листай</div></section>

<section class="idea"><div class="wrap"><p class="kick">Идея</p><h2 class="rv">Рост на надломах</h2><p class="lead rv">Она хотела, чтобы её приняли. Образ хорошей девочки стал тесен, и она разрешает себе силу. Конфликт проекта: быть удобной или быть настоящей.</p><blockquote class="rv">Кто остаётся, когда перестаёшь быть удобной?</blockquote>
<div class="facts rv"><div><b>3</b><span>образа: прощание, сила, дом с характером</span></div><div><b>5</b><span>роликов для первой главы</span></div><div><b>9:16</b><span>формат под Instagram, TikTok, VK Клипы и Shorts</span></div></div></div></section>

<section class="place"><div class="wrap"><p class="kick">Локация</p><h2 class="rv">Одна студия. Все сцены.</h2><p class="lead rv">Снимаем в одной интерьерной студии в Москве: классические стены, деревянные двери, зеркала, диван, кровать и стол в одном пространстве. Каждая зона отвечает за свою сцену, свет мы меняем внутри студии. Так три образа и пять роликов получают единый мир и снимаются подряд за одну аренду.</p>
<div class="rooms rv"><figure><img src="../img/c_black_5.jpg" alt=""><figcaption><b>Зона стола</b>Образ «Прощание», торт</figcaption></figure><figure><img src="../img/c_light_4.jpg" alt=""><figcaption><b>Проход с дверями</b>Образ «Сила», ролик 4</figcaption></figure><figure><img src="../img/c_light_5.jpg" alt=""><figcaption><b>Зона кровати</b>Образ «Дом», ролик 1</figcaption></figure><figure><img src="../img/c_light_0.jpg" alt=""><figcaption><b>Диван</b>Ролик 2, переход из дома на сцену</figcaption></figure><figure><img src="../img/c_light_3.jpg" alt=""><figcaption><b>Зеркало и туалетный столик</b>Ролик 3</figcaption></figure><figure><img src="../img/c_beauty_0.jpg" alt=""><figcaption><b>У окна</b>Ролик 5</figcaption></figure></div>
<ul class="need rv"><li>Классический интерьер</li><li>Деревянные двери</li><li>Зеркала и туалетный столик</li><li>Стол, диван и кровать в одном пространстве</li><li>Окна с мягким светом</li><li>Свечи и свет по согласованию со студией</li></ul><p class="cap">Фото на странице: референсы настроения. Для съёмки выбираем студию в Москве с похожим интерьером.</p></div></section>

<section class="motion"><div class="wrap"><p class="kick">Как это движется</p><h2 class="rv">Дом, стол и салют за спиной</h2><p class="lead rv">Референс из нашей прошлой работы. Один интерьер, один стол, а настроение меняется от тихого к громкому. Так мы строим переход «дом и сцена» внутри одной локации.</p><div class="mo rv"><figure><img src="media/n_fire.webp" alt="Она сидит за столом дома, за окном салют" loading="lazy"><figcaption>Референс движения 1</figcaption></figure></div></div></section>

<section><div class="wrap"><p class="kick">Что снимаем</p><h2 class="rv">Пять сниппетов для первой главы</h2><p class="lead rv">Сниппет показывает самый яркий момент песни за считанные секунды. Каждый ролик держится на одном приёме и одном припеве.</p><div class="clips">{clips}</div></div></section>

<section class="two"><div class="wrap"><p class="kick">Главный приём</p><h2 class="rv">Две Сандры</h2><p class="lead rv">Обе настоящие. Зритель видит, как одна переходит в другую. Этот переход повторяется в роликах, клипах и на обложках.</p>
<div class="split rv"><div class="h"><h3>Дома</h3><ul><li>Уют, плед в клетку, пижама, носочки</li><li>Тепло и просто</li><li>Перебирает волосы, приобнимает себя</li></ul></div><div class="s"><h3>На сцене</h3><ul><li>Сила, ей можно всё</li><li>Уверенный шаг без спешки, мало говорит</li><li>Знает, что впереди, и не рассказывает</li></ul></div></div></div></section>

<section><div class="wrap"><p class="kick">Образы</p><h2 class="rv">Три образа на декабрь</h2><p class="lead rv">Каждый образ проверяет свою часть истории и получает свой материал.</p><div class="looks">{looks}</div></div></section>

<section class="two"><div class="wrap"><p class="kick">Вайб</p><h2 class="rv">Старый шик с самоиронией</h2><p class="lead rv">Она выглядит роскошно, и ей разрешено всё. В красивом кадре одна деталь идёт не по правилам.</p>
<div class="mood rv"><img src="../img/c_fur_1.jpg" alt="" loading="lazy"><img src="../img/c_shine_0.jpg" alt="" loading="lazy"><img src="../img/c_white_1.jpg" alt="" loading="lazy"><img src="../img/c_black_3.jpg" alt="" loading="lazy"><img src="../img/c_light_2.jpg" alt="" loading="lazy"><img src="../img/c_shine_3.jpg" alt="" loading="lazy"><img src="../img/c_fur_5.jpg" alt="" loading="lazy"><img src="../img/c_white_5.jpg" alt="" loading="lazy"><img src="../img/c_fun_4.jpg" alt="" loading="lazy"><img src="../img/c_light_1.jpg" alt="" loading="lazy"></div><div class="vibe rv"><div><small>Основа</small>Белый, пудровый, чёрный<div class="pal"><i style="background:#f4eee4"></i><i style="background:#e4d3c6"></i><i style="background:#0c0807"></i></div></div><div><small>Акценты, по одному на образ</small>Красный, бордовый, горчичный, оливковый<div class="pal"><i style="background:#a11f25"></i><i style="background:#541521"></i><i style="background:#c99a4b"></i><i style="background:#6b6b3a"></i></div></div><div><small>Фактуры</small>Мех, перья, кружево, кожа, бархат, прозрачные ткани, металл</div><div><small>Свет</small>Тёплые лампы и свечи в интерьере, прямая вспышка и плёнка ночью</div><div><small>Места</small>Классический интерьер, деревянные двери, накрытый стол, зеркала, тёплые лампы</div><div><small>Предметы и знаки</small>Свеча, зеркало, торт, старый телефон, рамы. Солнце и красивая ведьма</div></div></div></section>

<section class="why"><div class="wrap"><p class="kick">Почему сниппеты</p><h2 class="rv">Знакомство начинается с отрывка</h2><p class="lead rv">Короткий фрагмент уже работает как главный способ найти новую музыку. Мы снимаем под этот сценарий.</p>
<ul class="rv"><li><span>TikTok опубликовал отчёт о музыке за 2026 год. Около 45% американских пользователей находят там новую музыку.</span><a href="https://socialmediatoday.com/news/tiktok-releases-2026-music-impact-report/875144" target="_blank" rel="noopener">Social Media Today</a></li><li><span>Среди американцев, следящих за музыкой, Instagram как источник новинок назвали 40%, TikTok 36%.</span><a href="https://dynamoi.com/learn/statistics/instagram-reels-music-discovery-statistics" target="_blank" rel="noopener">Dynamoi</a></li><li><span>Аналитики MIDiA отмечают, что знакомство начинается с фрагмента, и человек возвращается именно к этому моменту. Поэтому каждый ролик строим на одном припеве и одном образе.</span><a href="https://www.midiaresearch.com/blog/all-eyes-no-ears-new-midia-data-shows-why-virality-is-not-building-fandom" target="_blank" rel="noopener">MIDiA</a></li><li><span>В России сниппеты собраны и в VK Музыке: пользователь за несколько секунд решает, добавить ли трек целиком.</span><a href="https://vk.ru/@vkmusic-snippety-trekov-v-vk-muzyke" target="_blank" rel="noopener">VK Музыка</a></li></ul></div></section>

<section><div class="wrap"><p class="kick">Результат</p><h2 class="rv">Что получаем после съёмки</h2>
<div class="out rv"><div><b>3</b><span>образа, снятые и готовые к показу</span></div><div><b>5</b><span>сниппетов, смонтированных под вертикаль</span></div><div><b>2</b><span>подачи одной идеи: эмоциональная и прямая против сдержанной и взрослой</span></div><div><b>4</b><span>недели теста в январе, от трёх до четырёх</span></div></div>
<p class="lead rv" style="margin-top:44px">После теста понятно, какой припев, образ и возраст аудитории откликаются. Это основа для решения по релизу и следующим съёмкам.</p>
<div class="metrics rv"><span>Удержание в первые секунды</span><span>Досмотры</span><span>Сохранения</span><span>Репосты</span><span>Комментарии</span><span>Возраст и пол в статистике</span></div></div></section>

<section class="end"><div class="wrap"><p class="kick">Следующий шаг</p><h2 class="rv">Обсудим съёмку</h2><a class="btn" href="https://t.me/voron_in" target="_blank" rel="noopener">Написать в Telegram</a><p class="fine">Креативный директор проекта: Артём Воронин. Instagram принадлежит компании Meta, которую в России признали экстремистской организацией и запретили. Сроки предварительные.</p></div></section>
</main>
<footer><span>Сандра Радуан · съёмка сниппетов · декабрь 2026</span><span>Закрытая страница для лейбла и инвесторов</span></footer>
<script src="../assets/gsap.min.js"></script><script src="../assets/ScrollTrigger.min.js"></script>
<script>
if(!matchMedia('(prefers-reduced-motion:reduce)').matches&&window.gsap){{gsap.registerPlugin(ScrollTrigger);
gsap.utils.toArray('.rv').forEach(function(e){{gsap.to(e,{{opacity:1,y:0,duration:.9,ease:'power3.out',scrollTrigger:{{trigger:e,start:'top 88%'}}}})}});
gsap.from('.hero .in',{{opacity:0,y:30,duration:1.4,ease:'power3.out'}})}}else{{document.querySelectorAll('.rv').forEach(function(e){{e.style.opacity=1;e.style.transform='none'}})}}
</script></body></html>'''
open('index.html','w').write(html); print(len(html))

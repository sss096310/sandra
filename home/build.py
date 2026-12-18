fonts=open('../style.css').read().split('\n')[:6]
fonts='\n'.join(l.replace('url(assets/','url(../assets/') for l in fonts if l.startswith('@font-face'))
bwm=open('/tmp/plan/bwm.svg').read().replace('class="bwm"','class="mark"')
R=[
('Ночная машина','Сценическая Сандра: ночь, чёрная кожа или мех, дымный взгляд. Близко и дерзко.','Уличные огни и тёплый свет сбоку, своего света нет.','Ручная, лицо крупно, кадр горизонтальный.',''),
('Гирлянда и закрытые глаза','Домашняя Сандра: плед, пижама, тёплая гирлянда. Поёт тихо, мягко и спокойно.','Тёплый мягкий свет, гирлянда в кадре.','Неподвижная, крупный план на уровне лица.',''),
('Машина ночью, волосы летят','Своя сила в движении: кудри летят, образ хорошей девочки ломается на глазах.','Почти без света, видны только огни города и светлая одежда.','Неподвижная, кадр узкий.',''),
('Клавиши в машине','Домашняя Сандра в пижаме собирает песню. Уют и работа в одном кадре.','Мягкий тёплый свет в салоне.','Неподвижная, кадр горизонтальный.',''),
('Худи, смех и танец','Самоирония и хаос: смеётся над собой, двигается, не держит позу.','Тёплая гирлянда и мягкий боковой свет.','Неподвижная, двигается только она, в движении картинка размывается.',''),
('Кровать сверху, микрофон','Дом с характером: плед, пижама, носочки. Синий свет делает его кино.','Холодный синий свет на простынях и лице.','Строго сверху, вид сверху вниз.','RGB синий'),
('Кровать сверху, свет меняется','Домашняя и сценическая Сандра в одном кадре. Свет переключает её на глазах.','Нейтральный свет и синий, смена прямо в кадре.','Строго сверху.','RGB синий'),
('Окно и экран','Она пишет песни про себя. Здесь видно, как рождается песня, и вайб рабочей ночи.','Свет только от окна и экрана.','Неподвижная, экран в нижней части кадра.',''),
('Красная комната','Глубокий красный акцент, дерзкий взгляд, жесты в камеру. Сила без разрешения.','Красный свет, остальное тёмное.','Камера близко к лицу, кадр с чёрными полосами сверху и снизу.','RGB красный'),
('Двое у стены','Сценическая Сандра в чёрной коже. Идёт спокойно, говорит мало, знает, что впереди.','Холодный синий свет окна сзади, тёплый свет в комнате.','Неподвижная, один кадр, снизу вверх.',''),
('Плед крупно','Плед в клетку и взгляд в камеру. Самая близкая и домашняя Сандра.','Мягкий свет сбоку.','Камера почти вплотную к лицу, кадр горизонтальный.',''),
('Танец на улице ночью','Ночь, кудри, наушники. Сила и свобода, которым не нужно одобрение.','Уличный фонарь и вспышка.','Ручная, идёт рядом, кадр вертикальный.',''),
('Чёрно белое зерно','Надлом: лицо и волосы крупно, резкие вспышки. Драма в меру, как у Rosalía.','Тёмная комната, картинка с проектора на лице.','Крупный план лица и рук в темноте.','проектор'),
]
def card(i,c):
    name,what,light,cam,tag=c
    rn=f'{i+1:02d}'
    t=f'<span class="t">{tag}</span>' if tag else ''
    return f'''<article class="v rv"><div class="ph"><video src="media/l{rn}.mp4" autoplay muted loop playsinline preload="metadata"></video><span class="num">{rn}</span>{t}</div><h3>{name}</h3><p>{what}</p><p class="li"><b>Свет</b>{light}</p><p class="li"><b>Камера</b>{cam}</p><a href="media/v{rn}.mp4" target="_blank" rel="noopener">Открыть видео</a></article>'''
cards='<div class="vs">'+''.join(card(i,c) for i,c in enumerate(R))+'</div>'
html='''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Сандра Радуан. В раненом танце. Контент план</title>
<style>
'''+fonts+'''
:root{--bg:#0c0807;--cream:#ece4d6;--gold:#c99a4b;--dim:#9b8c80;--line:#2c211d;--pad:clamp(18px,4vw,64px);--serif:'Prata',Georgia,serif;--sans:'Manrope',system-ui,sans-serif}
*{box-sizing:border-box;margin:0;padding:0}html{scroll-behavior:smooth}
body{background:var(--bg);color:var(--cream);font:400 clamp(15px,1.15vw,18px)/1.6 var(--sans);overflow-x:hidden;-webkit-font-smoothing:antialiased}
a{color:inherit}h1,h2,h3{font-family:var(--serif);font-weight:400;line-height:1.1}
.nav{position:fixed;top:0;left:0;right:0;z-index:20;display:flex;justify-content:space-between;align-items:center;padding:14px var(--pad);background:linear-gradient(#0c0807f2,#0c080700)}
.nav .mark{height:48px;width:auto;color:var(--cream)}.nav span{font-size:11px;letter-spacing:.22em;text-transform:uppercase;color:var(--dim)}
.hero{min-height:80vh;display:grid;place-items:center;text-align:center;padding:120px var(--pad) 60px}
.hero h1{font-size:clamp(32px,5.4vw,76px);max-width:14ch;margin:0 auto}.hero p{max-width:44ch;margin:22px auto 0;color:#cfc3b3}
section{padding:clamp(56px,8vw,110px) var(--pad)}.wrap{max-width:1240px;margin:0 auto}
.kick{font-size:12px;letter-spacing:.3em;text-transform:uppercase;color:var(--gold);margin-bottom:16px}
h2{font-size:clamp(28px,4vw,56px);max-width:20ch}.lead{max-width:56ch;margin-top:18px;color:#cfc3b3}
.need{list-style:none;display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:1px;background:var(--line);border:1px solid var(--line);margin-top:40px}
.need li{background:var(--bg);padding:22px 24px}.need b{display:block;font-family:var(--serif);font-weight:400;font-size:22px;margin-bottom:4px}.need span{color:#cfc3b3;font-size:14px}.need a{color:var(--gold)}
.app{display:grid;grid-template-columns:1fr 1fr;gap:clamp(20px,3vw,44px);margin-top:40px}
.app ol{list-style:none;counter-reset:s;display:grid;gap:1px;background:var(--line);border:1px solid var(--line)}
.app li{counter-increment:s;background:var(--bg);padding:16px 20px 16px 58px;position:relative;font-size:15px}
.app li::before{content:counter(s);position:absolute;left:20px;top:14px;font-family:var(--serif);color:var(--gold);font-size:20px}
.app li b{color:var(--cream);font-weight:600}
.shots{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px;margin-top:20px}.shots figure{border:1px solid var(--line);border-radius:12px;overflow:hidden;background:#000}.shots img{width:100%;display:block}.shots figcaption{padding:8px 12px;font-size:12px;color:var(--dim)}.cap{font-size:12px;color:var(--dim);margin-top:14px}.sub{font-size:clamp(20px,2.2vw,28px);margin:44px 0 18px}.btn{display:inline-block;margin-top:26px;border:1px solid var(--gold);padding:14px 30px;border-radius:40px;text-decoration:none;letter-spacing:.12em;text-transform:uppercase;font-size:12px}
.light{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:1px;background:var(--line);border:1px solid var(--line);margin-top:40px}
.light div{background:var(--bg);padding:22px 24px;color:#e2d8c9;font-size:15px}.light small{display:block;font-size:11px;letter-spacing:.22em;text-transform:uppercase;color:var(--gold);margin-bottom:6px}
.vs{display:grid;grid-template-columns:repeat(4,1fr);gap:clamp(14px,1.8vw,26px);margin-top:44px}
.wk{margin:54px 0 -10px}.wk small{font-size:11px;letter-spacing:.24em;text-transform:uppercase;color:var(--gold)}.wk h3{font-size:clamp(24px,3vw,38px);margin-top:6px}.v .ph{position:relative;aspect-ratio:3/4;border-radius:14px;overflow:hidden;border:1px solid var(--line);background:#120d0b}.v video{width:100%;height:100%;object-fit:cover;display:block}
.num{position:absolute;top:10px;left:12px;font-family:var(--serif);font-size:22px;text-shadow:0 1px 8px #000}
.t{position:absolute;top:12px;right:12px;font-size:10px;letter-spacing:.16em;text-transform:uppercase;background:var(--gold);color:#0c0807;padding:5px 11px;border-radius:20px;font-weight:600}
.v h3{font-size:22px;margin:16px 0 6px}.v p{color:#cfc3b3;font-size:14px;line-height:1.5}
.li{margin-top:10px;padding:10px 12px;border-left:2px solid var(--gold);background:#ffffff08;color:#e2d8c9!important}.li b{display:block;font-size:10px;letter-spacing:.2em;text-transform:uppercase;color:var(--gold);margin-bottom:2px;font-weight:600}
.v a{display:inline-block;margin-top:12px;font-size:13px;color:var(--gold)}
.rv{opacity:0;transform:translateY(30px)}
footer{padding:28px var(--pad);border-top:1px solid var(--line);font-size:12px;color:var(--dim)}
@media(max-width:1000px){.vs{grid-template-columns:1fr 1fr}.app{grid-template-columns:1fr}}
@media(max-width:640px){.vs{grid-template-columns:1fr}.nav span{display:none}}
@media(prefers-reduced-motion:reduce){.rv{opacity:1;transform:none}}
</style></head><body>
<header class="nav">'''+bwm+'''<span>В раненом танце · контент план</span></header>
<main>
<section class="hero"><div><p class="kick">Контент план · дома</p><h1>В раненом танце</h1><p>Тринадцать референсов. В каждом как выглядит Сандра, какой свет и как стоит камера.</p></div></section>

<section><div class="wrap"><p class="kick">Идея</p><h2 class="rv">Рост на надломах</h2><p class="lead rv">Хорошая девочка в пледе заканчивается, и появляется сила. Двенадцать коротких роликов, в каждом одно понятное действие в кадре.</p>
</div></section>

<section><div class="wrap"><p class="kick">План</p><h2 class="rv">Референсы</h2>'''+cards+'''</div></section>

<section><div class="wrap"><p class="kick">Что нужно</p><h2 class="rv">Список</h2>
<ul class="need">
<li class="rv"><b>Два RGB света</b><span>Ссылка на модель будет здесь</span></li>
<li class="rv"><b>Штатив</b><span>Телефон на уровне глаз. Для видео 06 и 07 нужен вылет над кроватью</span></li>
<li class="rv"><b>Проектор</b><span>Один, для видео 13. Есть у нас</span></li>
<li class="rv"><b>Камера</b><span>iPhone, основная камера 1x</span></li>
</ul></div></section>

<section><div class="wrap"><p class="kick">Приложение</p><h2 class="rv">Blackmagic Camera</h2>
<p class="lead rv">Бесплатное приложение от Blackmagic Design. Все названия в нём на английском, поэтому ниже они в кавычках как на экране. Телефон держим вертикально.</p>
<a class="btn" href="https://apps.apple.com/app/id6449580241" target="_blank" rel="noopener">Blackmagic Camera в App Store</a>
<h3 class="sub rv">Один раз, перед первой съёмкой</h3>
<div class="app rv"><ol>
<li><b>Разрешение.</b> Внизу справа нажми «Settings», потом вкладка «Record», потом «Resolution». Выбери 4K или HD (это 1080p).</li>
<li><b>Кодек.</b> «Settings», «Record», «Codec». Выбери «HEVC (H.265)».</li>
<li><b>Цвет.</b> «Settings», «Record», «Color Space». Выбери «Rec.709».</li>
<li><b>Угол затвора.</b> «Settings», слева вкладка «Camera». Там переключи затвор со скорости на «Angle». Вернись на главный экран, теперь затвор показан в градусах.</li>
</ol><ol>
<li><b>Куда сохранять.</b> «Settings», слева вкладка «Media», пункт «Save Clips To». Выбери вариант, где ролики попадают и в приложение, и в Фото. Иначе есть риск потерять дубли.</li>
<li><b>Объектив.</b> Вверху слева нажми «Lens» и выбери основной, 1x.</li>
<li><b>Проверка.</b> Выйди на главный экран. Сверху должны стоять: разрешение, кадры, затвор, ISO, баланс белого.</li>
</ol></div><div class="shots rv"><figure><img src="https://images.blackmagicdesign.com/images/products/blackmagiccamera/landing/setup/setup-en-md.jpg" alt="" loading="lazy" onerror="this.parentNode.style.display='none'"><figcaption>Меню «Settings» и вкладка «Record»</figcaption></figure><figure><img src="https://images.blackmagicdesign.com/images/products/blackmagiccamera/landing/hud/adjustments/resolution-en.jpg" alt="" loading="lazy" onerror="this.parentNode.style.display='none'"><figcaption>Разрешение в верхней панели</figcaption></figure><figure><img src="https://images.blackmagicdesign.com/images/products/blackmagiccamera/landing/media/media-en-md.jpg" alt="" loading="lazy" onerror="this.parentNode.style.display='none'"><figcaption>Вкладка «Media»</figcaption></figure></div>
<h3 class="sub rv">Перед каждой съёмкой</h3>
<div class="app rv"><ol>
<li><b>Кадры в секунду.</b> На главном экране вверху слева нажми «FPS». Внизу появится шкала, выбери 24 или 30. Нажми «FPS» ещё раз, шкала закроется.</li>
<li><b>Затвор.</b> Нажми значение затвора в верхней панели, на шкале выставь 180°. Это ровно в два раза выше кадров: 1/48 для 24 и 1/60 для 30.</li>
<li><b>ISO.</b> Нажми «ISO» в верхней панели и опусти шкалу вниз. Если кадр тёмный, добавь свет, а не ISO.</li>
<li><b>Баланс белого.</b> Нажми «WB», выбери ручной режим и выставь на шкале 3200K для тёплых ламп и гирлянды или 5600K для дневного света.</li>
</ol><ol>
<li><b>Замок.</b> Нажми значок замка рядом с затвором и ISO, он станет синим. Теперь экспозиция не прыгает при смене света.</li>
<li><b>Фокус.</b> Коснись лица на экране. Если нужно зафиксировать, держи палец, пока не появится замок фокуса.</li>
<li><b>Старт.</b> Красная кнопка внизу. Для роликов 06 и 07 с сменой света замок экспозиции обязателен.</li>
</ol></div><div class="shots rv"><figure><img src="https://images.blackmagicdesign.com/images/products/blackmagiccamera/landing/hud/hud-adjustments-en-md.jpg" alt="" loading="lazy" onerror="this.parentNode.style.display='none'"><figcaption>Верхняя панель целиком</figcaption></figure><figure><img src="https://images.blackmagicdesign.com/images/products/blackmagiccamera/landing/hud/adjustments/frames-per-second-en.jpg" alt="" loading="lazy" onerror="this.parentNode.style.display='none'"><figcaption>«FPS»</figcaption></figure><figure><img src="https://images.blackmagicdesign.com/images/products/blackmagiccamera/landing/hud/adjustments/shutter-speed-en.jpg" alt="" loading="lazy" onerror="this.parentNode.style.display='none'"><figcaption>Затвор</figcaption></figure><figure><img src="https://images.blackmagicdesign.com/images/products/blackmagiccamera/landing/hud/adjustments/iso-en.jpg" alt="" loading="lazy" onerror="this.parentNode.style.display='none'"><figcaption>«ISO»</figcaption></figure><figure><img src="https://images.blackmagicdesign.com/images/products/blackmagiccamera/landing/hud/adjustments/white-balance-tint-en.jpg" alt="" loading="lazy" onerror="this.parentNode.style.display='none'"><figcaption>«WB»</figcaption></figure><figure><img src="https://images.blackmagicdesign.com/images/products/blackmagiccamera/landing/hud-controls/adjustments/touch-to-focus-en.jpg" alt="" loading="lazy" onerror="this.parentNode.style.display='none'"><figcaption>Фокус касанием</figcaption></figure></div><p class="cap">Скриншоты: Blackmagic Design.</p></div></section>

<section><div class="wrap"><p class="kick">Свет</p><h2 class="rv">Общие правила</h2>
<div class="light rv">
<div><small>Верхний свет</small>Выключаем. Он даёт тени под глазами.</div>
<div><small>Один источник главный</small>Второй только для цвета на стене или волосах.</div>
<div><small>RGB тише</small>Яркость на 20 до 40 процентов. Цвет должен быть заметен, лицо не должно гореть.</div>
<div><small>Окно</small>Сбоку, не спереди и не сзади, если нет задумки.</div>
</div></div></section>

<section><div class="wrap">XX
</main>
<footer>Сандра Радуан · съёмка дома · рабочая страница</footer>
<script src="../assets/gsap.min.js"></script><script src="../assets/ScrollTrigger.min.js"></script>
<script>
if(!matchMedia('(prefers-reduced-motion:reduce)').matches&&window.gsap){gsap.registerPlugin(ScrollTrigger);
gsap.utils.toArray('.rv').forEach(function(e){gsap.to(e,{opacity:1,y:0,duration:.8,ease:'power3.out',scrollTrigger:{trigger:e,start:'top 92%'}})})}else{document.querySelectorAll('.rv').forEach(function(e){e.style.opacity=1;e.style.transform='none'})}
</script></body></html>'''
open('index.html','w').write(html)

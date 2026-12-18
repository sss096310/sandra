fonts=open('../style.css').read().split('\n')[:6]
fonts='\n'.join(l.replace('url(assets/','url(../assets/') for l in fonts if l.startswith('@font-face'))
bwm=open('/tmp/plan/bwm.svg').read().replace('class="bwm"','class="mark"')
V=[
('Ночной город','Лицо близко, ночной город за окном, волосы в движении.','Без своего света. Огни города и один тёплый источник сбоку. Экспозицию держим по лицу.','',''),
('Гирлянда и взгляд вбок','Крупный план, поёт с закрытыми глазами, гирлянда сверху, мягкий свет.','Гирлянда в кадре фоном. Тёплая лампа сбоку, чуть выше глаз. Камера на уровне лица.','',''),
('Волосы в темноте','Тёмная комната, белая вещь, резкий поворот головы, волосы в кадр.','Один RGB свет сбоку и чуть сзади, тусклый. Лицо должно только угадываться.','2 RGB',''),
('Клавиши и розовые слова','Сидит с клавишами и ноутбуком в пижаме, рядом друг в наушниках. Крупные розовые слова на экране.','Мягкий тёплый свет лампы. Слова добавляем в монтаже.','',''),
('Худи и гирлянда','Капюшон, смех, танец, камера стоит и всё размывается от движения.','Тёплая гирлянда и мягкий боковой свет. Штатив неподвижно, двигается только она.','',''),
('Кровать сверху','Камера сверху над кроватью, микрофон у рта, старый телевизор, синий свет.','Один RGB синий сбоку на стену и простыни. Лицо подсвечивает экран телевизора или ноутбука.','1 RGB',''),
('Кровать, смена света','Та же кровать сверху. Свет резко меняется с нейтрального на насыщенный синий.','Нейтральная лампа и один RGB. Меняем свет прямо в дубле, по счёту на строчке песни.','1 RGB',''),
('Окно и экран','Ночной вид из окна, на переднем плане экран с проектом песни.','Свет только от экрана и окна. Яркость экрана вниз, чтобы не пересвечивался.','',''),
('Красная комната','Очки, руки в кадре, красные слова на экране. Камера почти у лица.','Красный RGB спереди сбоку на низкой яркости. Второй свет выключен, комната тёмная.','1 RGB',''),
('Стена и синее окно','Один неподвижный кадр у стены, холодное синее окно позади.','Холодный свет сзади от окна или RGB, тёплая лампа спереди. Штатив, ничего не двигается.','2 RGB',''),
('Плед крупно','Очень крупный план на цветном пледе, взгляд в камеру, белые слова.','Мягкий свет окна сбоку. Камера в тридцати сантиметрах от лица, фокус на глазах.','',''),
('Ночной танец','Идёт и танцует с наушниками, волосы летят, вспышка в кадре.','Ручная камера, свет вспышки телефона или лампы. Снимаем кто то второй или телефон на шее.','',''),
('Арт эдит, проектор','Чёрно белое зерно, синие вспышки, лицо и руки крупно в темноте.','Проектор бросает картинку на лицо и стену. Свет в комнате выключен, RGB синий добавляем на волосы. Картинку для проектора и монтаж готовим мы.','проектор',''),
]
def card(i,v):
    n=f'{i+1:02d}'
    t=f'<span class="t">{v[3]}</span>' if v[3] else ''
    return f'''<article class="v rv"><div class="ph"><video src="media/l{n}.mp4" autoplay muted loop playsinline preload="metadata"></video><span class="num">{n}</span>{t}</div><h3>{v[0]}</h3><p>{v[1]}</p><p class="li"><b>Свет</b>{v[2]}</p><a href="media/v{n}.mp4" target="_blank" rel="noopener">Открыть видео целиком</a></article>'''
cards=''.join(card(i,v) for i,v in enumerate(V))
html='''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Сандра Радуан. Как снимать дома</title>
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
.btn{display:inline-block;margin-top:26px;border:1px solid var(--gold);padding:14px 30px;border-radius:40px;text-decoration:none;letter-spacing:.12em;text-transform:uppercase;font-size:12px}
.light{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:1px;background:var(--line);border:1px solid var(--line);margin-top:40px}
.light div{background:var(--bg);padding:22px 24px;color:#e2d8c9;font-size:15px}.light small{display:block;font-size:11px;letter-spacing:.22em;text-transform:uppercase;color:var(--gold);margin-bottom:6px}
.vs{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(14px,1.8vw,26px);margin-top:44px}
.v .ph{position:relative;aspect-ratio:3/4;border-radius:14px;overflow:hidden;border:1px solid var(--line);background:#120d0b}.v video{width:100%;height:100%;object-fit:cover;display:block}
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
<header class="nav">'''+bwm+'''<span>Дома · декабрь 2026</span></header>
<main>
<section class="hero"><div><h1>Как снимать дома</h1><p>Тринадцать референсов. К каждому свет и ссылка на видео.</p></div></section>

<section><div class="wrap"><p class="kick">Что нужно</p><h2 class="rv">Список</h2>
<ul class="need">
<li class="rv"><b>Два RGB света</b><span>Ссылка на модель будет здесь</span></li>
<li class="rv"><b>Штатив</b><span>Телефон на уровне глаз. Для видео 06 и 07 нужен вылет над кроватью</span></li>
<li class="rv"><b>Проектор</b><span>Один, для видео 13. Есть у нас</span></li>
<li class="rv"><b>Камера</b><span>Ссылка будет здесь</span></li>
</ul></div></section>

<section><div class="wrap"><p class="kick">Приложение</p><h2 class="rv">Blackmagic Camera</h2>
<p class="lead rv">Бесплатное приложение от Blackmagic Design. Ручные настройки как на кинокамере.</p>
<div class="app rv"><ol>
<li><b>Разрешение.</b> 4K, если хватает памяти, иначе 1080p.</li>
<li><b>Частота кадров.</b> 24 для кино, 30 для живого вайба.</li>
<li><b>Угол затвора.</b> 180°. На 24 это 1/48, на 30 это 1/60.</li>
<li><b>ISO.</b> Как можно ниже. Если картинка тёмная, добавляем свет, а не ISO.</li>
<li><b>Баланс белого.</b> Вручную. 3200K для тёплых ламп и гирлянды, 5600K для дневного света.</li>
</ol><ol>
<li><b>Фокус.</b> Вручную на глазах и не трогаем в дубле.</li>
<li><b>Кодек.</b> HEVC (H.265), битрейт повыше.</li>
<li><b>Цвет.</b> Rec.709, чтобы кадр выглядел как есть.</li>
<li><b>Камера.</b> Основная, 1x. Фронтальная даёт хуже.</li>
<li><b>Перед стартом.</b> Включить режим полёта и не беспокоить, чтобы ничего не прилетело в дубль.</li>
</ol></div>
<a class="btn" href="https://apps.apple.com/app/id6449580241" target="_blank" rel="noopener">Blackmagic Camera в App Store</a></div></section>

<section><div class="wrap"><p class="kick">Свет</p><h2 class="rv">Общие правила</h2>
<div class="light rv">
<div><small>Верхний свет</small>Выключаем. Он даёт тени под глазами.</div>
<div><small>Один источник главный</small>Второй только для цвета на стене или волосах.</div>
<div><small>RGB тише</small>Яркость на 20 до 40 процентов. Цвет должен быть заметен, лицо не должно гореть.</div>
<div><small>Окно</small>Сбоку, не спереди и не сзади, если нет задумки.</div>
</div></div></section>

<section><div class="wrap"><p class="kick">Референсы</p><h2 class="rv">Тринадцать видео</h2>
<div class="vs">'''+cards+'''</div></div></section>
</main>
<footer>Сандра Радуан · съёмка дома · рабочая страница</footer>
<script src="../assets/gsap.min.js"></script><script src="../assets/ScrollTrigger.min.js"></script>
<script>
if(!matchMedia('(prefers-reduced-motion:reduce)').matches&&window.gsap){gsap.registerPlugin(ScrollTrigger);
gsap.utils.toArray('.rv').forEach(function(e){gsap.to(e,{opacity:1,y:0,duration:.8,ease:'power3.out',scrollTrigger:{trigger:e,start:'top 92%'}})})}else{document.querySelectorAll('.rv').forEach(function(e){e.style.opacity=1;e.style.transform='none'})}
</script></body></html>'''
open('index.html','w').write(html)

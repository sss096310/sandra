fonts=open('../style.css').read().split('\n')[:6]
fonts='\n'.join(l.replace('url(assets/','url(../assets/') for l in fonts if l.startswith('@font-face'))
bwm=open('/tmp/plan/bwm.svg').read().replace('class="bwm"','class="mark"')
R=[
('Ночная машина, волосы летят',[1,3],'Сценическая Сандра. Ночь, чёрная кожа или мех, дымный взгляд. Близко и дерзко.',
 ['Главное, чтобы разлетались волосы и держался вайб.','Отдельные моменты снимаем в слоумо.','Для съёмки ускоряем трек и снимаем под ускоренный, чтобы потом замедлить картинку.','Свет лёгкий и небольшой, он слегка освещает лицо. Без вспышки в лицо и без сильного искусственного света, чтобы получился вайб, а не глянец.'],''),
('Дома под фортепиано',[2],'Она поёт дома, очень красиво, под аккомпанемент фортепиано или чего то подобного.',[],''),
('Едут в машине, клавиши и акапелла',[4],'Одна и та же Сандра, без отдельных образов.',['Едут в фургоне. Можно вызвать Майбах В класса и покататься по Москве.','В кадре играет на клавишах и поёт трек акапеллой.'],''),
('Кровать сверху',[6,7],'',['Камера сверху. На кровати лежат атрибуты.','Одну часть кадров снимаем при обычном белом свете, другую в красном и в синем.'],'RGB красный и синий'),
('Дорожка, вид из машины',[8],'Вид от первого лица: будто она едет в машине и снимает этот рилс. Видно, как рождается трек рабочей ночью.',['Субтитры не ставим.','Запускаем полностью готовый трек и показываем, как идёт дорожка.'],''),
('Вайб на камеру',[9],'Повайбить на камеру в таком формате.',['Снимаем на широкоугольный объектив, 13 мм в Blackmagic.','Нужно около пяти кадров, просто как она вайбует.','Потом нарезаем и ставим субтитры сверху.'],'RGB красный'),
('У зеркала',[10],'Камера у зеркала, она будто куда то собирается и поёт свой трек.',['Можно чуть спеть Борщевского.','Вайб не школьницы, а чуть более glamorous, но с приколом.'],''),
('Плед',[11],'Статичный кадр на красивом фоне, около кровати.',['Плед спущен с кровати.','Плед не в клетку, красивый и приятный.','Кадр горизонтальный, как в референсе.'],''),
('Танец на улице ночью',[12],'Ночь, кудри, наушники. Сила и свобода, которым не нужно одобрение. Чил.',[],''),
('Проектор на стене',[14,16],'Проектор бросает картинку на стену, рядом стоит человек в тени. Белые слова песни.',['Картинку для проектора и монтаж готовим мы.'],'проектор'),
('Арт эдит',[15],'Девушка на цветном фоне с красными словами песни, быстрая смена картинки.',['Снимаем её крупно, оформление делаем в монтаже на нашей стороне.'],''),
('Крупные кадры',[13],'Красивые близкие крупные кадры, как она вайбует у стены.',['Можно в обычном белом свете, это не принципиально.','Материал присылаете нам, монтаж на нашей стороне.'],''),
]
DIM={14:(720,1280),15:(960,720),16:(1080,720),1:(960,540),2:(720,1280),3:(720,1280),4:(1276,718),6:(956,718),7:(980,718),8:(720,1280),9:(720,1280),10:(720,1280),11:(1276,718),12:(720,1280),13:(720,1280)}
def card(i,c):
    name,refs,what,steps,tag=c
    n=f'{i+1:02d}'
    vids=''
    for r in refs:
        rn=f'{r:02d}';w,h=DIM[r]
        vw='48%' if len(refs)>1 else ('100%' if w>h else '55%')
        vids+=f'<figure style="width:{vw}"><video src="media/l{rn}.mp4" width="{w}" height="{h}" autoplay muted loop playsinline preload="metadata"></video><a href="media/v{rn}.mp4" target="_blank" rel="noopener">Открыть видео</a></figure>'
    t=f'<span class="t">{tag}</span>' if tag else ''
    ul=''.join(f'<li>{x}</li>' for x in steps)
    ul=f'<ul class="st">{ul}</ul>' if ul else ''
    wh=f'<p class="wh">{what}</p>' if what else ''
    return f'''<article class="row rv"><div class="m">{vids}</div><div class="tx"><span class="num">{n}</span>{t}<h3>{name}</h3>{wh}{ul}</div></article>'''
cards='<div class="rows">'+''.join(card(i,c) for i,c in enumerate(R))+'</div>'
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
.shots{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px;margin-top:20px}.shots figure{border:1px solid var(--line);border-radius:12px;overflow:hidden;background:#000}.shots img{width:100%;display:block}.shots figcaption{padding:8px 12px;font-size:12px;color:var(--dim)}.cap{font-size:12px;color:var(--dim);margin-top:14px}.rows{display:grid;gap:clamp(30px,4vw,60px);margin-top:44px}.row{display:grid;grid-template-columns:minmax(260px,520px) 1fr;gap:clamp(20px,3vw,48px);align-items:start;padding-top:clamp(26px,3vw,44px);border-top:1px solid var(--line)}.m{display:flex;flex-wrap:wrap;gap:12px;align-items:flex-start}.m figure{margin:0}.m video{width:100%;height:auto;display:block;border-radius:12px;border:1px solid var(--line);background:#000}.m a{display:inline-block;margin-top:8px;font-size:13px;color:var(--gold)}.tx{position:relative}.tx .num{position:static;text-shadow:none;display:inline-block;font-family:var(--serif);color:var(--gold);font-size:22px}.tx .t{position:static;display:inline-block;margin-left:12px;font-size:10px;letter-spacing:.16em;text-transform:uppercase;background:var(--gold);color:#0c0807;padding:5px 11px;border-radius:20px;font-weight:600}.tx h3{font-size:clamp(24px,3vw,40px);margin:10px 0 14px}.wh{color:#e2d8c9;max-width:56ch}.st{list-style:none;margin-top:16px;display:grid;gap:10px;max-width:56ch}.st li{padding:10px 14px;border-left:2px solid var(--gold);background:#ffffff08;color:#cfc3b3}@media(max-width:800px){.row{grid-template-columns:1fr}}.sub{font-size:clamp(20px,2.2vw,28px);margin:44px 0 18px}.btn{display:inline-block;margin-top:26px;border:1px solid var(--gold);padding:14px 30px;border-radius:40px;text-decoration:none;letter-spacing:.12em;text-transform:uppercase;font-size:12px}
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
<section class="hero"><div><p class="kick">Контент план · дома</p><h1>В раненом танце</h1><p>Двенадцать роликов. В каждом что снимаем и как.</p></div></section>



<section><div class="wrap"><p class="kick">План</p><h2 class="rv">Что снимаем</h2>'''+cards+'''</div></section>

<section><div class="wrap"><p class="kick">Что нужно</p><h2 class="rv">Список</h2>
<ul class="need">
<li class="rv"><b>Два RGB света</b><span>Ссылка на модель будет здесь</span></li>
<li class="rv"><b>Штатив</b><span>Для кровати сверху нужен вылет над кроватью</span></li>
<li class="rv"><b>Проектор</b><span>Для ролика «Проектор на стене»</span></li>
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
<li><b>Объектив.</b> Вверху слева нажми «Lens». Обычно основной, 1x. Для ролика «Вайб на камеру» выбери широкоугольный, 13 мм.</li>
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
<li><b>Старт.</b> Красная кнопка внизу. Для кровати со сменой света замок экспозиции обязателен.</li>
</ol></div><div class="shots rv"><figure><img src="https://images.blackmagicdesign.com/images/products/blackmagiccamera/landing/hud/hud-adjustments-en-md.jpg" alt="" loading="lazy" onerror="this.parentNode.style.display='none'"><figcaption>Верхняя панель целиком</figcaption></figure><figure><img src="https://images.blackmagicdesign.com/images/products/blackmagiccamera/landing/hud/adjustments/frames-per-second-en.jpg" alt="" loading="lazy" onerror="this.parentNode.style.display='none'"><figcaption>«FPS»</figcaption></figure><figure><img src="https://images.blackmagicdesign.com/images/products/blackmagiccamera/landing/hud/adjustments/shutter-speed-en.jpg" alt="" loading="lazy" onerror="this.parentNode.style.display='none'"><figcaption>Затвор</figcaption></figure><figure><img src="https://images.blackmagicdesign.com/images/products/blackmagiccamera/landing/hud/adjustments/iso-en.jpg" alt="" loading="lazy" onerror="this.parentNode.style.display='none'"><figcaption>«ISO»</figcaption></figure><figure><img src="https://images.blackmagicdesign.com/images/products/blackmagiccamera/landing/hud/adjustments/white-balance-tint-en.jpg" alt="" loading="lazy" onerror="this.parentNode.style.display='none'"><figcaption>«WB»</figcaption></figure><figure><img src="https://images.blackmagicdesign.com/images/products/blackmagiccamera/landing/hud-controls/adjustments/touch-to-focus-en.jpg" alt="" loading="lazy" onerror="this.parentNode.style.display='none'"><figcaption>Фокус касанием</figcaption></figure></div><p class="cap">Скриншоты: Blackmagic Design.</p></div></section>



<section><div class="wrap">XX
</main>
<footer>Сандра Радуан · съёмка дома · рабочая страница</footer>
<script src="../assets/gsap.min.js"></script><script src="../assets/ScrollTrigger.min.js"></script>
<script>
if(!matchMedia('(prefers-reduced-motion:reduce)').matches&&window.gsap){gsap.registerPlugin(ScrollTrigger);
gsap.utils.toArray('.rv').forEach(function(e){gsap.to(e,{opacity:1,y:0,duration:.8,ease:'power3.out',scrollTrigger:{trigger:e,start:'top 92%'}})})}else{document.querySelectorAll('.rv').forEach(function(e){e.style.opacity=1;e.style.transform='none'})}
</script></body></html>'''
open('index.html','w').write(html)

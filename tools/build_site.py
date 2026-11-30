# -*- coding: utf-8 -*-
"""Builds the static pages of the Oedipus the King site into the repository root.
Run: python3 tools/build_site.py"""
import json, os, html
from data_a import A
from data_b import B

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LINES = A + B
CTX = json.load(open(os.path.join(os.path.dirname(__file__), 'context.json'), encoding='utf-8'))
E = html.escape

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Reem+Kufi:wght@500;700&family=Noto+Naskh+Arabic:wght@400;600;700&family=Cardo:ital,wght@0,400;0,700;1,400&display=swap">')
CHEV_R = '<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 6l6 6-6 6"/></svg>'
CHEV_L = '<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 6l-6 6 6 6"/></svg>'


def page(fname, title, body, script='', cls='', head=''):
    doc = f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#120B08">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 64 64%27%3E%3Ccircle cx=%2732%27 cy=%2732%27 r=%2730%27 fill=%27%236B1420%27/%3E%3Ctext x=%2732%27 y=%2745%27 font-size=%2738%27 text-anchor=%27middle%27 fill=%27%23D9B36A%27 font-family=%27serif%27%3E%CE%9F%3C/text%3E%3C/svg%3E">
<title>{E(title)}</title>
{FONTS}
<link rel="stylesheet" href="assets/site.css">
{head}</head>
<body>
<main class="app {cls}">
{body}
</main>
{script}
</body>
</html>
'''
    open(os.path.join(ROOT, fname), 'w', encoding='utf-8').write(doc)


def bar(n):
    cnt = f'<span class="count">{n} / 04</span>' if n else '<span class="count" style="font-size:18px">Class 2027</span>'
    return f'<div class="bar"><a class="back" href="index.html">{CHEV_R}<span>الرئيسية</span></a>{cnt}</div>'


def nxt(href, label):
    return f'<a class="pill wide" href="{href}"><span>{label}</span>{CHEV_L}</a>'


# ------------------------------------------------------------------ home
panels = [
    ('story.html', '<img src="assets/scene.webp" alt="مشهد من فيديو قصة أوديب">', 'الحكاية', 'قصة أوديب كاملة في فيديو من دقيقتين ونصف.', 'شاهد'),
    ('text.html', '<div class="num">02</div>', 'النص والترجمة', 'الأصل اليوناني للمقطع وترجمته إلى العربية.', 'ادخل'),
    ('analysis.html', '<div class="num">03</div>', 'اللغة والتحليل', 'تحليل صرفي ونحوي لكل كلمة في الأبيات.', 'ادخل'),
    ('context.html', '<div class="num">04</div>', 'السياق والتفسير', 'سوفوكليس وعصره والأسطورة ودلالة المقطع.', 'ادخل'),
]
ph = ''.join(f'<article class="panel" data-d="{i}">{top}<h2>{t}</h2><p>{d}</p><a class="pill" href="{h}">{b}</a></article>'
             for i, (h, top, t, d, b) in enumerate(panels))
embers = ''.join(f'<span class="em" aria-hidden="true" style="left:{l}%;animation-delay:{dl}s"></span>'
                 for l, dl in ((10, 0), (30, 2.2), (55, 4.1), (77, 1.1), (90, 5.3)))
home = f'''{embers}
<header class="home-head">
<div class="gr" lang="el">Οἰδίπους Τύραννος</div>
<h1>أوديب ملكًا</h1>
</header>
<div class="hero" aria-hidden="true"><div class="disc"></div><img src="assets/bust.webp" alt="" width="640" height="395" fetchpriority="high" decoding="async"></div>
<div class="stage" id="stage"><div class="ring">{ph}</div></div>
<div class="ctl">
<button class="round" type="button" id="prev" aria-label="السابق">{CHEV_R}</button>
<div class="n" id="n" aria-live="polite">1 / 4</div>
<button class="round" type="button" id="next" aria-label="التالي">{CHEV_L}</button>
</div>
<p class="sub">تراجيديا سوفوكليس · الأبيات 1357 إلى 1368</p>
<p class="foot"><a href="team.html" lang="en" dir="ltr">MYTHOS UNVEILED · Class 2027</a></p>'''
home_js = '''<script>
(function(){
var ps=[].slice.call(document.querySelectorAll('.panel')),a=0,touched=false,n=document.getElementById('n');
function draw(){ps.forEach(function(p,i){var d=(i-a+4)%4;p.dataset.d=d;p.setAttribute('aria-hidden',d===0?'false':'true');
  var l=p.querySelector('a');if(l)l.tabIndex=d===0?0:-1;});n.textContent=(a+1)+' / 4';}
function go(k,user){a=(a+k+4)%4;if(user)touched=true;draw();}
document.getElementById('next').onclick=function(){go(1,true)};
document.getElementById('prev').onclick=function(){go(-1,true)};
ps.forEach(function(p,i){p.addEventListener('click',function(e){if(p.dataset.d!=='0'){e.preventDefault();a=i;touched=true;draw();}})});
var st=document.getElementById('stage'),x0=null;
st.addEventListener('touchstart',function(e){x0=e.touches[0].clientX},{passive:true});
st.addEventListener('touchend',function(e){if(x0===null)return;var dx=e.changedTouches[0].clientX-x0;x0=null;if(Math.abs(dx)>40)go(dx>0?1:-1,true)},{passive:true});
document.addEventListener('keydown',function(e){if(e.key==='ArrowLeft')go(1,true);if(e.key==='ArrowRight')go(-1,true)});
var rm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
if(!rm)setInterval(function(){if(!touched&&!document.hidden)go(1,false)},3600);
draw();
})();
</script>'''
page('index.html', 'أوديب ملكًا · MYTHOS UNVEILED', home, home_js, head='<link rel="preload" as="image" href="assets/bust.webp" type="image/webp">\n')

# ------------------------------------------------------------------ text & translation
TX = [
 ('Οἰδίπους', 'أوديب', '', ['Οὔκουν πατρός γ’ ἂν φονεὺς', 'ἦλθον οὐδὲ νυμφίος', 'βροτοῖς ἐκλήθην ὧν ἔφυν ἄπο.'],
  'بالتأكيد ما كنتُ لأسفك دم أبي، ولا دُعيتُ بين البشر زوجًا لتلك التي ولدتني من رحمها.'),
 ('Οἰδίπους', 'أوديب', '', ['νῦν δ’ ἄθεος μέν εἰμ’, ἀνοσίων δὲ παῖς,', 'ὁμολεχὴς δ’ ἀφ’ ὧν αὐτὸς ἔφυν τάλας.'],
  'أما الآن فأنا ابن مدنَّس ومنبوذ من الآلهة، أنا البائس الذي وُلد من نفس الرحم الذي أنجبتُ منه أبنائي!'),
 ('Οἰδίπους', 'أوديب', '', ['εἰ δέ τι πρεσβύτερον ἔτι κακοῦ κακόν,', 'τοῦτ’ ἔλαχ’ Οἰδίπους.'],
  'إذا كان هناك ما هو أكثر سوءًا… فكان هذا من نصيب أوديب!'),
 ('Χορός', 'الكورس', ' chorus', ['Οὐκ οἶδ’ ὅπως σε φῶ βεβουλεῦσθαι καλῶς·', 'κρείσσων γὰρ ἦσθα μηκέτ’ ὢν ἢ ζῶν τυφλός.'],
  'لا أدري كيف أقول إنك قد أحسنت التدبير، فمن الأفضل لك أن تموت على أن تعيش أعمى.'),
]
cards = ''
for i, (gw, aw, cls, gls, tr) in enumerate(TX):
    g = ''.join(f'<span class="gl" lang="el">{E(x)}</span>' for x in gls)
    cards += (f'<div class="slot" style="animation-delay:{i*0.12:.2f}s"><button class="flip x" type="button" aria-pressed="false">'
              f'<span class="face front{cls}" dir="ltr" style="text-align:left"><span class="who" lang="el">{gw}</span>{g}</span>'
              f'<span class="face back" dir="rtl" style="text-align:right"><span class="who">{aw}</span><span class="tr">{E(tr)}</span></span>'
              f'</button></div>')
text = f'''{bar('02')}
<h1>النص والترجمة</h1>
<div class="hint"><p>اضغط على أي بطاقة لقلبها بين اليونانية والعربية.</p><button class="pill ghost" type="button" id="all" style="min-height:44px;padding:0 16px;font-size:15px;flex-shrink:0">ترجمة الكل</button></div>
<div class="cards">{cards}</div>
{nxt('analysis.html', 'التالي: اللغة والتحليل')}'''
text_js = '''<script>
(function(){
var fs=[].slice.call(document.querySelectorAll('.flip')),all=document.getElementById('all');
function on(f){return f.getAttribute('aria-pressed')==='true'}
function sync(){all.textContent=fs.every(on)?'النص اليوناني':'ترجمة الكل'}
fs.forEach(function(f){f.onclick=function(){f.setAttribute('aria-pressed',on(f)?'false':'true');sync()}});
all.onclick=function(){var v=fs.every(on)?'false':'true';fs.forEach(function(f){f.setAttribute('aria-pressed',v)});sync()};
})();
</script>'''
page('text.html', 'النص والترجمة · أوديب ملكًا', text, text_js)

# ------------------------------------------------------------------ language & analysis
open(os.path.join(ROOT, 'assets', 'analysis-data.js'), 'w', encoding='utf-8').write(
    'window.LINES=' + json.dumps(LINES, ensure_ascii=False, separators=(',', ':')) + ';\n')
analysis = f'''{bar('03')}
<h1>اللغة والتحليل</h1>
<div class="stepper">
<button class="round" type="button" id="pl" aria-label="السطر السابق" style="width:44px;height:44px">{CHEV_R}</button>
<div class="lbl" id="ll" aria-live="polite">السطر 1 من 8</div>
<button class="round" type="button" id="nl" aria-label="السطر التالي" style="width:44px;height:44px">{CHEV_L}</button>
</div>
<div class="band"><div class="gr" lang="el" id="bg"></div><div class="ar" id="ba"></div></div>
<div class="chips" id="chips" role="group" aria-label="كلمات السطر"></div>
<div class="wordbox"><div id="sw">
<button class="flip y wcard" type="button" id="card" aria-pressed="false">
<span class="face front"><span class="w" lang="el" id="w"></span><span class="lemma" lang="el" id="lemma"></span><span class="mean" id="mean"></span><span class="tap">اضغط لعرض التحليل</span></span>
<span class="face back" dir="rtl">
<span><span class="lab">Morphological Analysis</span><span class="morph" id="morph"></span></span>
<span><span class="lab">Syntactical Analysis</span><span class="fn" id="fn" hidden></span><span class="txt" id="synt"></span></span>
<span><span class="lab">Functions in Context</span><span class="txt" id="func"></span></span>
<span class="note" id="note" hidden></span>
<span class="review" id="review" hidden></span>
</span>
</button>
</div></div>
<p class="lit" id="lit" hidden></p>
{nxt('context.html', 'التالي: السياق والتفسير')}'''
analysis_js = '''<script src="assets/analysis-data.js"></script>
<script>
(function(){
var L=window.LINES,li=0,wi=0,$=function(i){return document.getElementById(i)};
function fix(s){return String(s||'').replace(/([\\u0370-\\u03ff\\u1f00-\\u1fff][\\u2019\\-])/g,'$1\\u200e')}
function word(){var x=L[li].words[wi],c=$('card');c.setAttribute('aria-pressed','false');
  $('w').textContent=x.w;$('lemma').textContent=x.lemma===x.w?'':x.lemma;$('mean').textContent=fix(x.mean);
  var sy=x.synt||'',fm=/^(Syntactical Function: [^.]*)\\.\\s*(.*)$/.exec(sy),fn=$('fn');fn.hidden=!fm;fn.textContent=fm?fm[1]:'';
  $('morph').textContent=fix(x.morph);$('synt').textContent=fix(fm?fm[2]:sy);$('func').textContent=fix(x.func);
  var n=$('note');n.hidden=!x.note;n.textContent=fix(x.note);var r=$('review');r.hidden=!x.review;r.textContent=fix(x.review);
  [].forEach.call($('chips').children,function(b,i){b.setAttribute('aria-pressed',i===wi?'true':'false')});
  var s=$('sw');s.classList.remove('swing');void s.offsetWidth;s.classList.add('swing');}
function line(){var l=L[li];$('ll').textContent='السطر '+(li+1)+' من '+L.length;$('bg').textContent=l.g;$('ba').textContent=l.ar;
  var ch=$('chips');ch.innerHTML='';l.words.forEach(function(x,i){var b=document.createElement('button');b.type='button';b.className='chip';b.lang='el';
    b.textContent=x.w;b.onclick=function(){wi=i;word()};ch.appendChild(b)});
  var t=$('lit');t.hidden=!l.lit;t.innerHTML='';if(l.lit){var b=document.createElement('b');b.textContent='المعنى الأدبي للجملة';t.appendChild(b);t.appendChild(document.createTextNode(l.lit))}
  wi=0;word();try{history.replaceState(null,'','#l'+(li+1))}catch(e){}}
$('pl').onclick=function(){li=(li+L.length-1)%L.length;line()};
$('nl').onclick=function(){li=(li+1)%L.length;line()};
$('card').onclick=function(){var c=$('card');c.setAttribute('aria-pressed',c.getAttribute('aria-pressed')==='true'?'false':'true')};
var m=/^#l([1-8])$/.exec(location.hash);if(m)li=+m[1]-1;
line();
})();
</script>'''
page('analysis.html', 'اللغة والتحليل · أوديب ملكًا', analysis, analysis_js)

# ------------------------------------------------------------------ context & interpretation
def row(t=None, d=None, k=None, hl=False):
    a = f'<span class="t">{t}</span>' if t else ''
    b = f'<span class="k">{k}</span>' if k else ''
    return f'<div class="row{" hl" if hl else ""}">{a}{b}<span class="d">{d}</span></div>'

ST = [
 ('سوفوكليس', '<p class="lead">أحد أعظم ثلاثة شعراء تراجيديين في اليونان مع إسخيلوس ويوربيديس. وُلد في كولونوس قرب أثينا، وعاش معظم حياته فيها.</p>'
  '<div class="tiles"><div class="row"><span class="big">123</span><span class="d">مسرحية تقريبًا</span></div><div class="row"><span class="big">+20</span><span class="d">فوزًا بالمركز الأول</span></div><div class="row"><span class="big">406</span><span class="d">ق.م · الوفاة</span></div></div>'
  '<h3>مناصبه في أثينا</h3>' + row(k='443 ق.م', d='وزير خزانة') + row(k='من 441 إلى 440 ق.م', d='قائد عام مع بريكليس')
  + row(k='نحو 420 ق.م', d='قائد عام مع نيكياس') + row(k='عامي 412 و411 ق.م', d='واحد من عشرة مستشارين لإدارة شؤون أثينا')),
 ('العصر الذهبي الأثيني', '<p class="k" style="margin:0;font-size:15px">من 480 إلى 404 ق.م</p>'
  + row('عصر بريكليس', 'من نحو 461 إلى 429 ق.م: تعزيز قوة أثينا السياسية والعسكرية ودعم الحياة الثقافية.')
  + row('الديمقراطية الأثينية', 'مشاركة المواطنين الذكور الأحرار في القرار، مع استبعاد النساء والعبيد والأجانب.')
  + row('الازدهار المعماري', 'بناء البارثينون على الأكروبوليس بين 447 و432 ق.م رمزًا لقوة أثينا.')
  + row('الفكر والأدب', 'سقراط وأفلاطون، وازدهار التراجيديا مع إسخيلوس وسوفوكليس ويوربيديس.')
  + row('المسرحية في زمنها', 'يُرجَّح أن «أوديب ملكًا» عُرضت بين 428 و425 ق.م، بعد طاعون أثينا سنة 430 ق.م.', hl=True)),
 ('الشخصيات الرئيسية', row('أوديب <span class="k">· ملك طيبة</span>', 'يبحث عن قاتل لايوس، فيكتشف أنه ابن لايوس ويوكاستا وأنه تزوج أمه دون علم.', hl=True)
  + row('يوكاستا <span class="k">· ملكة طيبة</span>', 'زوجة أوديب وأمه الحقيقية، وأرملة لايوس، وشقيقة كريون.')
  + row('كريون <span class="k">· شقيق يوكاستا</span>', 'يحمل رسالة أبولو من دلفي، ويتهمه أوديب بالتآمر عليه.')
  + row('تيريسياس <span class="k">· العرّاف الأعمى</span>', 'يتردد ثم يخبر أوديب بأنه هو القاتل الذي يبحث عنه.')
  + row('لايوس <span class="k">· الملك السابق</span>', 'والد أوديب الحقيقي. لا يظهر على المسرح، والبحث عن قاتله يكشف الحقيقة.')),
 ('ملخص الأسطورة', '<img src="assets/scene.webp" alt="أوديب ويوكاستا في مشهد من الفيديو">'
  + row('<span class="k gr">1</span> النبوءة', 'نبوءة تحذّر لايوس: ابنه سيقتله ويتزوج أمه. يُترك الطفل في الجبال فينقذه راعٍ.')
  + row('<span class="k gr">2</span> الطريق', 'يهرب أوديب من كورنث، ويقتل في الطريق رجلًا غريبًا هو أبوه لايوس.')
  + row('<span class="k gr">3</span> العرش', 'يحل لغز أبي الهول، فيُنصَّب ملكًا على طيبة ويتزوج يوكاستا.')
  + row('<span class="k gr">4</span> الحقيقة', 'ينتشر الطاعون، ويبحث عن القاتل حتى يكتشف أنه هو نفسه.')
  + row('<span class="k gr">5</span> العقاب', 'تنهي يوكاستا حياتها، ويفقأ أوديب عينيه ويُنفى من طيبة.')),
 ('دلالة المقطع', row('أوديب', 'يتمنى لو مات قبل أن يسفك دم أبيه ويتزوج أمه، ويصف نفسه بأنه مدنَّس ومكروه من الآلهة.', hl=True)
  + row('الكورس', 'لا يرى قرار أوديب سليمًا، ويرى أن الموت كان أفضل له من الحياة فاقدًا للبصر.')
  + '<h3>لماذا هذا المقطع؟</h3>'
  + row('<span class="k gr">1</span> ذروة الأحداث', 'يصوّر أوديب منهارًا بعد معرفة الحقيقة القاسية.')
  + row('<span class="k gr">2</span> القدر لا مفر منه', 'مهما حاول الإنسان الهروب من قدره، يسير نحوه دون أن يدرك.')
  + row('<span class="k gr">3</span> حوار يكشف الصراع', 'يُظهر تحوّل أوديب من ملك يطلب الحقيقة إلى إنسان يواجه مصيره.')),
]
SHORT = ['سوفوكليس', 'العصر الذهبي', 'الشخصيات', 'الأسطورة', 'دلالة المقطع']


def detail(blocks):
    out, in_ul = '', False
    for b in blocks:
        if b[0] == 'li':
            if not in_ul: out += '<ul>'; in_ul = True
            out += f'<li><strong>{E(b[1])}:</strong> {E(b[2])}</li>'
            continue
        if in_ul: out += '</ul>'; in_ul = False
        tag = {'h': 'h3', 's': 'h4', 'p': 'p'}[b[0]]
        out += f'<{tag}>{E(b[1])}</{tag}>'
    return out + ('</ul>' if in_ul else '')

stops = ''.join(f'<button class="stop" type="button" data-i="{i}" aria-label="المحطة {i+1}: {SHORT[i]}">{i+1}</button>' for i in range(5))
secs = ''.join(f'<section class="station" data-i="{i}" aria-label="{t}"><div class="st-head"><h2>{t}</h2>'
               f'<button class="more" type="button" data-i="{i}">اقرأ التفاصيل</button></div>{body}</section>' for i, (t, body) in enumerate(ST))
tpl = ''.join(f'<template id="d{i}">{detail(CTX[i])}</template>' for i in range(5))
context = f'''{bar('04')}
<h1>السياق والتفسير</h1>
<nav class="stops" aria-label="محطات الرحلة">{stops}</nav>
<div class="board">{secs}</div>
<div class="nav2"><button class="pill ghost" type="button" id="pv">السابق</button><span class="place" id="place" aria-live="polite"></span><button class="pill" type="button" id="nx">التالي</button></div>
<p class="foot"><a href="team.html" lang="en" dir="ltr">MYTHOS UNVEILED · Class 2027</a></p>
<div class="veil" id="veil"><div class="sheet" role="dialog" aria-modal="true" aria-labelledby="sh-t">
<div class="sheet-head"><div><small id="sh-k"></small><strong id="sh-t"></strong></div><button class="pill" type="button" id="close">إغلاق</button></div>
<div class="sheet-body" id="sh-b" tabindex="0"></div>
</div></div>
{tpl}'''
context_js = '''<script>
(function(){
var T=''' + json.dumps([t for t, _ in ST], ensure_ascii=False) + ''',s=0,$=function(i){return document.getElementById(i)},
 secs=[].slice.call(document.querySelectorAll('.station')),stops=[].slice.call(document.querySelectorAll('.stop')),veil=$('veil'),last=null;
function show(i){s=(i+5)%5;secs.forEach(function(x,k){x.classList.toggle('on',k===s)});
  stops.forEach(function(x,k){if(k===s)x.setAttribute('aria-current','step');else x.removeAttribute('aria-current')});
  $('place').textContent='المحطة '+(s+1)+' من 5';try{history.replaceState(null,'','#s'+(s+1))}catch(e){}}
function open(i){last=document.activeElement;$('sh-k').textContent='المحطة '+(i+1)+' · النص الكامل';$('sh-t').textContent=T[i];
  var b=$('sh-b');b.innerHTML='';b.appendChild($('d'+i).content.cloneNode(true));b.scrollTop=0;veil.classList.add('on');document.body.style.overflow='hidden';$('close').focus();}
function close(){veil.classList.remove('on');document.body.style.overflow='';if(last)last.focus();}
stops.forEach(function(b){b.onclick=function(){show(+b.dataset.i)}});
[].forEach.call(document.querySelectorAll('.more'),function(b){b.onclick=function(){open(+b.dataset.i)}});
$('pv').onclick=function(){show(s-1);window.scrollTo(0,0)};$('nx').onclick=function(){show(s+1);window.scrollTo(0,0)};
$('close').onclick=close;veil.addEventListener('click',function(e){if(e.target===veil)close()});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&veil.classList.contains('on'))close()});
var m=/^#s([1-5])$/.exec(location.hash);show(m?+m[1]-1:0);
})();
</script>'''
page('context.html', 'السياق والتفسير · أوديب ملكًا', context, context_js)

# ------------------------------------------------------------------ story (video)
CH = [(0, 'طيبة والطاعون', 'المدينة تحت الوباء، وأوديب يخاطب شعبه.'),
      (20.6, 'مواجهة تيريسياس', 'العرّاف الأعمى يواجه الملك بالحقيقة.'),
      (55, 'الطريق', 'عودة إلى الماضي: لقاء أوديب بلايوس.'),
      (78, 'انكشاف الحقيقة', 'أوديب يدرك من يكون، ويوكاستا معه.'),
      (118, 'العقاب والمنفى', 'أوديب يفقأ عينيه ويغادر طيبة.')]
DUR = 149.57
def mmss(x): return f'{int(x)//60}:{int(x)%60:02d}'
chs = ''.join(f'<button class="chap" type="button" data-t="{t}" aria-pressed="false"><span class="n">{i+1}</span>'
              f'<span><span class="tt">{a}</span><span class="dd">{d}</span></span><span class="tm">{mmss(t)}</span></button>' for i, (t, a, d) in enumerate(CH))
marks = ''.join(f'<b style="left:{t/DUR*100:.1f}%"></b>' for t, _, _ in CH)
story = f'''{bar('01')}
<h1>الحكاية</h1>
<div class="screen"><div class="frame" id="frame">
<video id="v" controls playsinline preload="auto" poster="assets/ch1.jpg" src="assets/oedipus-lite.mp4">متصفحك لا يدعم تشغيل الفيديو.</video>
</div></div>
<div class="track" aria-hidden="true"><u id="bufbar" style="width:0"></u><i id="fill" style="width:0"></i>{marks}</div>
<div class="q"><span>الجودة</span>
<button class="qb" type="button" data-src="assets/oedipus-lite.mp4" aria-pressed="true">خفيفة</button>
<button class="qb" type="button" data-src="assets/oedipus-v2.mp4" aria-pressed="false">عالية</button>
<span class="buf" id="buf" aria-live="polite"></span></div>
<div class="chaps">{chs}</div>
{nxt('text.html', 'التالي: النص والترجمة')}'''
story_js = '''<script>
(function(){
var v=document.getElementById('v'),cs=[].slice.call(document.querySelectorAll('.chap')),fill=document.getElementById('fill'),fr=document.getElementById('frame'),D=''' + str(DUR) + ''';
function mark(){var t=v.currentTime,k=0;cs.forEach(function(c,i){if(t>=+c.dataset.t-0.2)k=i});
  cs.forEach(function(c,i){c.setAttribute('aria-pressed',i===k?'true':'false')});fill.style.width=Math.min(100,t/(v.duration||D)*100)+'%';}
cs.forEach(function(c){c.onclick=function(){v.currentTime=+c.dataset.t;var p=v.play();if(p&&p.catch)p.catch(function(){});
  fr.classList.remove('tilt');void fr.offsetWidth;fr.classList.add('tilt');mark();fr.scrollIntoView({block:'nearest',behavior:'smooth'})}});
v.addEventListener('timeupdate',mark);v.addEventListener('seeked',mark);mark();
var buf=document.getElementById('buf'),bb=document.getElementById('bufbar'),qs=[].slice.call(document.querySelectorAll('.qb')),busy=false;
function prog(){var d=v.duration||D,e=0;for(var i=0;i<v.buffered.length;i++){if(v.buffered.start(i)<=v.currentTime+0.5)e=Math.max(e,v.buffered.end(i))}
  var p=Math.min(100,Math.round(e/d*100));bb.style.width=p+'%';if(!busy)buf.textContent=p>=100?'تم تحميل الفيديو كاملًا':(p>0?'تم تحميل '+p+'%':'');}
v.addEventListener('progress',prog);v.addEventListener('timeupdate',prog);
v.addEventListener('waiting',function(){busy=true;buf.textContent='جاري التحميل…'});
['playing','canplay','seeked'].forEach(function(n){v.addEventListener(n,function(){busy=false;prog()})});
function setQ(src,keep){var t=v.currentTime,pl=!v.paused;qs.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.src===src?'true':'false')});
  if(v.getAttribute('src')===src)return;v.setAttribute('src',src);v.load();bb.style.width='0';
  if(keep)v.addEventListener('loadedmetadata',function h(){v.removeEventListener('loadedmetadata',h);v.currentTime=t;if(pl){var p=v.play();if(p&&p.catch)p.catch(function(){})}});
  try{localStorage.setItem('oedipus-q',src)}catch(e){}}
qs.forEach(function(b){b.onclick=function(){setQ(b.dataset.src,true)}});
try{var sv=localStorage.getItem('oedipus-q');if(sv&&qs.some(function(b){return b.dataset.src===sv}))setQ(sv,false)}catch(e){}
})();
</script>'''
page('story.html', 'الحكاية · أوديب ملكًا', story, story_js)

# ------------------------------------------------------------------ team
NAMES = ['مروة سيد ابوحسيبه', 'مروة ابراهيم عبدالنور', 'ملك عمرو احمد', 'بسمله سيد عواد', 'تقي احمد عبدالمقصود', 'رحمه الله محمد سعيد',
         'هاجر السيد محمد', 'حنين مدحت محمد', 'امنيه ايمن الحسيني', 'تقي درويش احمد', 'سلمي احمد عبد الفتاح', 'شدوي اشرف محمد',
         'سناء عبد الحميد جلال', 'رفاء طارق فاروق']
nm = ''.join(f'<li style="animation-delay:{0.25+i*0.07:.2f}s">{E(n)}</li>' for i, n in enumerate(NAMES))
team = f'''{bar('')}
<header class="crest">
<h1 lang="en">MYTHOS UNVEILED</h1>
<p>قسم الحضارة واللغات الأوروبية القديمة</p>
<p>النصوص اليونانية · كود 3</p>
</header>
<div class="sup"><small>تحت إشراف</small><strong>د. نسرين أمير</strong></div>
<h2>فريق العمل</h2>
<ul class="names">{nm}</ul>'''
page('team.html', 'فريق العمل · MYTHOS UNVEILED', team, cls='team')

open(os.path.join(ROOT, 'robots.txt'), 'w').write('User-agent: *\nDisallow: /\n')
print('built', [f for f in sorted(os.listdir(ROOT)) if f.endswith('.html')], 'words', sum(len(l['words']) for l in LINES))

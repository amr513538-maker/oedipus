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
<link rel="stylesheet" href="assets/site.css?v=3">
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

# ------------------------------------------------------------------ shared pieces of the deck screens
def bar2(n, title):
    return (f'<div class="bar"><a class="back" href="index.html">{CHEV_R}<span>الرئيسية</span></a>'
            f'<h1>{title}</h1><span class="count s">{n} / 04</span></div>')


def nav3(end_href, end_label):
    return (f'<div class="nav3"><button class="round" type="button" id="pv" aria-label="السابق">{CHEV_R}</button>'
            f'<div class="cnt" aria-live="polite"><b id="c1"></b><small id="c2"></small></div>'
            f'<button class="pill" type="button" id="nx"><span id="nxl">التالي</span>{CHEV_L}</button>'
            f'<a class="pill" id="end" href="{end_href}" hidden><span>{end_label}</span>{CHEV_L}</a></div>')


DECK_JS = '''function deckKit(sw,deck){
return{anim:function(dir){sw.classList.remove('nx','pv');void sw.offsetWidth;sw.classList.add(dir<0?'pv':'nx');
  var r=deck.getBoundingClientRect();if(r.top<0)window.scrollBy(0,r.top-12)},
 keys:function(next,prev){var x0=null,y0=0;
  deck.addEventListener('touchstart',function(e){x0=e.touches[0].clientX;y0=e.touches[0].clientY},{passive:true});
  deck.addEventListener('touchend',function(e){if(x0===null)return;var dx=e.changedTouches[0].clientX-x0,dy=e.changedTouches[0].clientY-y0;x0=null;
   if(Math.abs(dx)>60&&Math.abs(dx)>Math.abs(dy)*1.8){if(dx>0)next();else prev()}},{passive:true});
  document.addEventListener('keydown',function(e){if(e.key==='ArrowLeft')next();if(e.key==='ArrowRight')prev()})}}}
function press(el,on){el.setAttribute('aria-pressed',on?'true':'false')}
'''

# ------------------------------------------------------------------ text & translation
# (short name, speaker in Greek, speaker in Arabic, [(verse number, line)], translation, first analysis line)
TX = [
 ('أوديب 1', 'Οἰδίπους', 'أوديب', [('', 'Οὔκουν πατρός γ’ ἂν φονεὺς'), ('', 'ἦλθον οὐδὲ νυμφίος'), ('', 'βροτοῖς ἐκλήθην ὧν ἔφυν ἄπο.')],
  'بالتأكيد ما كنتُ لأسفك دم أبي، ولا دُعيتُ بين البشر زوجًا لتلك التي ولدتني من رحمها.', 1),
 ('أوديب 2', 'Οἰδίπους', 'أوديب', [('1360', 'νῦν δ’ ἄθεος μέν εἰμ’, ἀνοσίων δὲ παῖς,'), ('', 'ὁμολεχὴς δ’ ἀφ’ ὧν αὐτὸς ἔφυν τάλας.')],
  'أما الآن فأنا ابن مدنَّس ومنبوذ من الآلهة، أنا البائس الذي وُلد من نفس الرحم الذي أنجبتُ منه أبنائي!', 4),
 ('أوديب 3', 'Οἰδίπους', 'أوديب', [('1365', 'εἰ δέ τι πρεσβύτερον ἔτι κακοῦ κακόν,'), ('', 'τοῦτ’ ἔλαχ’ Οἰδίπους.')],
  'إذا كان هناك ما هو أكثر سوءًا… فكان هذا من نصيب أوديب!', 6),
 ('الكورس', 'Χορός', 'الكورس', [('', 'Οὐκ οἶδ’ ὅπως σε φῶ βεβουλεῦσθαι καλῶς·'), ('', 'κρείσσων γὰρ ἦσθα μηκέτ’ ὢν ἢ ζῶν τυφλός.')],
  'لا أدري كيف أقول إنك قد أحسنت التدبير، فمن الأفضل لك أن تموت على أن تعيش أعمى.', 7),
]
ORN = '<div class="orn" aria-hidden="true"><i></i></div>'


def vl(num, line):
    n = f'<span class="vn">{num}</span>' if num else ''
    return f'<div class="vl" lang="el">{n}{E(line)}</div>'


ucards = ''
for i, (nm_, sg, sa, gls, tr, ln) in enumerate(TX):
    ucards += (f'<article class="card2 unit" data-i="{i}"{"" if i == 0 else " hidden"}>'
               f'<div class="hd sp"><span class="sa">{sa}</span><span class="sg" lang="el">{sg}</span></div>'
               f'<div class="bd"><div><span class="lba">النص اليوناني</span>{"".join(vl(n, t) for n, t in gls)}</div>{ORN}'
               f'<div><span class="lba">الترجمة</span><p class="tr2">{E(tr)}</p></div>'
               f'<a class="deep" href="analysis.html#l{ln}w1"><span>تحليل كلمات هذا المقطع</span>{CHEV_L}</a></div></article>')
groups, trans = [], []
for nm_, sg, sa, gls, tr, ln in TX:
    if not groups or groups[-1][0] != sg:
        groups.append((sg, [])); trans.append((sa, []))
    groups[-1][1].extend(gls); trans[-1][1].append(tr)
full = ''.join(f'<div><span class="sgl" lang="el">{sg}</span>{"".join(vl(n, t) for n, t in gls)}</div>' for sg, gls in groups) + ORN
full += ''.join(f'<div><span class="lba">{sa}</span>{"".join(f"<p class=tr2>{E(t)}</p>" for t in trs)}</div>' for sa, trs in trans)
n_lines = sum(len(x[3]) for x in TX)
upills = ''.join(f'<button class="pl" type="button" data-i="{i}">{x[0]}</button>' for i, x in enumerate(TX))
text = f'''{bar2('02', 'النص والترجمة')}
<div class="tabs" role="group" aria-label="طريقة العرض"><button class="tab" type="button" id="tU">مقطع مقطع</button><button class="tab" type="button" id="tF">النص كاملًا</button></div>
<nav class="pills p4" id="pills" aria-label="المقاطع">{upills}</nav>
<div class="deck" id="deck"><div class="sw" id="sw">{ucards}
<article class="card2 full" id="cf" hidden><div class="hd"><small>أوديب ملكًا · الأبيات 1357 إلى 1368</small><h2>النص كاملًا</h2></div><div class="bd">{full}</div></article>
</div></div>
{nav3('analysis.html', 'اللغة والتحليل')}'''
text_js = '<script>\n' + DECK_JS + '''(function(){
var $=function(i){return document.getElementById(i)},us=[].slice.call(document.querySelectorAll('.unit')),ps=[].slice.call($('pills').children),
 N=us.length,TOTAL=''' + str(n_lines) + ''',u=0,full=false,kit=deckKit($('sw'),$('deck'));
function draw(dir){us.forEach(function(x,i){x.hidden=full||i!==u});$('cf').hidden=!full;
 ps.forEach(function(b,i){press(b,!full&&i===u)});press($('tU'),!full);press($('tF'),full);
 var start=full||u===0,end=full||u===N-1,k=us[u].querySelectorAll('.vl').length;
 $('pv').setAttribute('aria-disabled',start?'true':'false');$('nx').hidden=end;$('end').hidden=!end;
 $('c1').textContent=full?'النص كاملًا':'المقطع '+(u+1)+' من '+N;
 $('c2').textContent=full?TOTAL+' أسطر · '+N+' مقاطع':(k===2?'سطران':k+' أسطر')+' من '+TOTAL;
 try{history.replaceState(null,'',full?'#all':'#u'+(u+1))}catch(e){}
 if(dir)kit.anim(dir)}
function go(i,f,dir){u=i;full=f;draw(dir)}
function next(){if(!full&&u<N-1)go(u+1,false,1)}
function prev(){if(!full&&u>0)go(u-1,false,-1)}
ps.forEach(function(b,i){b.onclick=function(){go(i,false,i>=u?1:-1)}});
$('tU').onclick=function(){go(u,false,-1)};$('tF').onclick=function(){go(u,true,1)};
$('nx').onclick=next;$('pv').onclick=prev;kit.keys(next,prev);
var m=/^#u([1-4])$/.exec(location.hash);if(m)u=+m[1]-1;if(location.hash==='#all')full=true;
draw(1);
})();
</script>'''
page('text.html', 'النص والترجمة · أوديب ملكًا', text, text_js)

# ------------------------------------------------------------------ language & analysis
# Line-level sections of the team's file (lines 6 and 8).
LINES[5]['overall'] = {'intro': 'يمكن تقسيم الجملة إلى جزأين:', 'parts': [
    {'t': 'جملة الشرط', 'g': '', 'a': 'إذا كان هناك شر أقدم من الشر.'},
    {'t': 'جملة جواب الشرط', 'g': '', 'a': 'فإن أوديبوس قد نال ذلك النصيب.'}]}
LINES[5]['expr'] = [
    {'g': 'εἰ δέ', 'a': 'تقديم افتراض أو شرط.'},
    {'g': 'τι πρεσβύτερον', 'a': 'التعبير عن وجود شيء أقدم.'},
    {'g': 'ἔτι κακοῦ', 'a': 'تأكيد المقارنة مع شر آخر.'},
    {'g': 'τοῦτ’ ἔλαχ’', 'a': 'التعبير عن حصول الشخص على هذا النصيب.'},
    {'g': 'Οἰδίπους', 'a': 'تحديد الشخصية التي وقع عليها هذا المصير.'}]
LINES[7]['overall'] = {'intro': 'يمكن تقسيم الجملة إلى جزأين:', 'parts': [
    {'t': 'الجزء الأول', 'g': 'κρείσσων γὰρ ἦσθα', 'a': 'فقد كنت أفضل.'},
    {'t': 'الجزء الثاني', 'g': 'μηκέτ’ ὢν ἢ ζῶν τυφλός', 'a': 'ألا تكون موجودًا بدلًا من أن تعيش أعمى.'}]}
LINES[7]['expr'] = [
    {'g': 'κρείσσων γὰρ', 'a': 'التعبير عن الأفضلية والتعليل.'},
    {'g': 'μηκέτ’ ὢν', 'a': 'التعبير عن عدم الوجود أو الموت.'},
    {'g': 'ἢ ζῶν', 'a': 'المقارنة بين الموت والحياة.'},
    {'g': 'ζῶν τυφλός', 'a': 'وصف حالة الحياة مع العمى.'}]
open(os.path.join(ROOT, 'assets', 'analysis-data.js'), 'w', encoding='utf-8').write(
    'window.LINES=' + json.dumps(LINES, ensure_ascii=False, separators=(',', ':')) + ';\n')
lpills = ''.join(f'<button class="pl" type="button" aria-label="السطر {i+1}">{i+1}</button>' for i in range(len(LINES)))
analysis = f'''{bar2('03', 'اللغة والتحليل')}
<div class="pills p8" id="pills" role="group" aria-label="السطور">{lpills}</div>
<div class="band"><div class="cap" id="cap"></div><div class="words" id="words" dir="ltr" role="group" aria-label="كلمات السطر"></div><div class="ar" id="ba"></div></div>
<div class="tabs" role="group" aria-label="طريقة العرض"><button class="tab" type="button" id="tW">كلمة كلمة</button><button class="tab" type="button" id="tL">السطر كاملًا</button></div>
<div class="deck" id="deck"><div class="sw" id="sw">
<article class="card2" id="cw">
<div class="hd"><div class="w" lang="el" id="w"></div><div class="lm"><span class="lemma" lang="el" id="lemma"></span><span id="dash" aria-hidden="true">—</span><span class="mean" id="mean"></span></div></div>
<div class="bd">
<div><span class="lab">Morphological Analysis</span><span class="morph" id="morph"></span></div>
<div><span class="lab">Syntactical Analysis</span><span class="fn" id="fn" hidden></span><span class="txt" id="synt"></span></div>
<div><span class="lab">Functions in Context</span><span class="txt" id="func"></span></div>
<div class="note" id="note" hidden></div>
<div class="review" id="review" hidden></div>
</div>
</article>
<article class="card2" id="cl" hidden>
<div class="hd"><small>تحليل السطر كاملًا</small><div class="lg" lang="el" id="lg"></div></div>
<div class="bd">
<div><span class="lba">الترجمة</span><span class="txt" id="la"></span></div>
<div id="ov" hidden><span class="lba">التحليل العام</span><span class="lab">Overall Syntactical Analysis</span><span class="txt" id="intro"></span><ol class="parts" id="parts"></ol></div>
<div id="ex" hidden><span class="lba">وظائف التراكيب داخل السياق</span><span class="lab">Functions of Expressions</span><div class="ex" id="exprs"></div></div>
<div id="lt" hidden><span class="lba">المعنى الأدبي للجملة</span><span class="txt" id="litp"></span></div>
<div><span class="lba">كلمات السطر</span><div id="gloss"></div></div>
</div>
</article>
</div></div>
{nav3('context.html', 'السياق والتفسير')}'''
analysis_js = '<script src="assets/analysis-data.js?v=3"></script>\n<script>\n' + DECK_JS + '''(function(){
var L=window.LINES,N=L.length,TOTAL=0,li=0,wi=0,isW=true,$=function(i){return document.getElementById(i)},kit=deckKit($('sw'),$('deck')),
 ps=[].slice.call($('pills').children);
L.forEach(function(l){TOTAL+=l.words.length});
function fix(s){return String(s||'').replace(/([\\u0370-\\u03ff\\u1f00-\\u1fff][\\u2019\\-])/g,'$1\\u200e')}
function el(tag,cls,txt){var e=document.createElement(tag);if(cls)e.className=cls;if(txt!=null)e.textContent=txt;return e}
function gr(tag,cls,txt){var e=el(tag,cls,txt);e.lang='el';return e}
function sent(box,t){box.innerHTML='';String(t).split(/\\.\\s+/).forEach(function(p,i,a){if(!p)return;if(i<a.length-1)p+='.';
 var ar=(p.match(/[\\u0600-\\u06ff]/g)||[]).length,ot=(p.match(/[A-Za-z\\u0370-\\u03ff\\u1f00-\\u1fff]/g)||[]).length,d=el('span','ns',fix(p));
 d.dir=ar>=ot?'rtl':'ltr';box.appendChild(d)})}
function word(x){$('w').textContent=x.w;var same=x.lemma===x.w;$('lemma').hidden=same;$('dash').hidden=same;$('lemma').textContent=x.lemma;$('mean').textContent=fix(x.mean);
 var sy=x.synt||'',fm=/^Syntactical Function:\\s*([^.]*)\\.\\s*(.*)$/.exec(sy),fn=$('fn');fn.hidden=!fm;fn.textContent=fm?fm[1]:'';
 $('morph').textContent=fix(x.morph);var st=fm?fm[2]:sy;$('synt').hidden=!st;$('synt').textContent=fix(st);$('func').textContent=fix(x.func);
 var n=$('note');n.hidden=!x.note;sent(n,x.note||'');var r=$('review');r.hidden=!x.review;r.textContent=fix(x.review)}
function whole(l){$('lg').textContent=l.g;$('la').textContent=l.ar;
 var o=l.overall;$('ov').hidden=!o;var p=$('parts');p.innerHTML='';
 if(o){$('intro').textContent=o.intro;o.parts.forEach(function(x,i){var it=el('li'),d=el('div');it.appendChild(el('span','n',String(i+1)));
  d.appendChild(el('b',null,x.t));if(x.g)d.appendChild(gr('span','g',x.g));d.appendChild(el('span','a',fix(x.a)));it.appendChild(d);p.appendChild(it)})}
 var xs=$('exprs');xs.innerHTML='';$('ex').hidden=!l.expr;
 (l.expr||[]).forEach(function(x){var d=el('div');d.appendChild(gr('span','g',x.g));d.appendChild(el('span','a',fix(x.a)));xs.appendChild(d)});
 $('lt').hidden=!l.lit;$('litp').textContent=l.lit||'';
 var g=$('gloss');g.innerHTML='';l.words.forEach(function(x,i){var b=el('button','gw');b.type='button';b.appendChild(gr('b',null,x.w));b.appendChild(el('span',null,fix(x.mean)));
  b.onclick=function(){go(li,i,true,-1)};g.appendChild(b)})}
function draw(dir){var l=L[li],n=l.words.length,before=0,i;for(i=0;i<li;i++)before+=L[i].words.length;
 ps.forEach(function(b,k){press(b,k===li)});$('cap').textContent='السطر '+(li+1)+' من '+N+' · اضغط على أي كلمة';
 var ws=$('words');ws.innerHTML='';l.words.forEach(function(x,k){var b=gr('button','wd',x.w);b.type='button';press(b,isW&&k===wi);
  b.onclick=function(){go(li,k,true,k>=wi?1:-1)};ws.appendChild(b)});
 $('ba').textContent=l.ar;press($('tW'),isW);press($('tL'),!isW);$('cw').hidden=!isW;$('cl').hidden=isW;
 if(isW)word(l.words[wi]);else whole(l);
 var start=isW?(li===0&&wi===0):li===0,end=isW?(li===N-1&&wi===n-1):li===N-1;
 $('pv').setAttribute('aria-disabled',start?'true':'false');$('pv').setAttribute('aria-label',isW?'الكلمة السابقة':'السطر السابق');
 $('nx').hidden=end;$('end').hidden=!end;$('nxl').textContent=isW?'الكلمة التالية':'السطر التالي';
 $('c1').textContent=isW?'الكلمة '+(wi+1)+' من '+n:'السطر '+(li+1)+' من '+N;
 $('c2').textContent=isW?(before+wi+1)+' من '+TOTAL+' كلمة':n+' كلمات في السطر';
 try{history.replaceState(null,'','#l'+(li+1)+(isW?'w'+(wi+1):''))}catch(e){}
 if(dir)kit.anim(dir)}
function go(a,b,w,dir){li=a;wi=b;isW=w;draw(dir)}
function next(){var n=L[li].words.length;if(!isW){if(li<N-1)go(li+1,0,false,1);return}
 if(wi<n-1)go(li,wi+1,true,1);else if(li<N-1)go(li+1,0,true,1)}
function prev(){if(!isW){if(li>0)go(li-1,0,false,-1);return}
 if(wi>0)go(li,wi-1,true,-1);else if(li>0)go(li-1,L[li-1].words.length-1,true,-1)}
ps.forEach(function(b,k){b.onclick=function(){go(k,0,isW,k>=li?1:-1)}});
$('tW').onclick=function(){go(li,wi,true,-1)};$('tL').onclick=function(){go(li,wi,false,1)};
$('nx').onclick=next;$('pv').onclick=prev;kit.keys(next,prev);
var m=/^#l([1-8])(?:w(\\d+))?$/.exec(location.hash);
if(m){li=+m[1]-1;if(m[2]){wi=Math.min(L[li].words.length,Math.max(1,+m[2]))-1}else{isW=false}}
draw(1);
})();
</script>'''
page('analysis.html', 'اللغة والتحليل · أوديب ملكًا', analysis, analysis_js)

# ------------------------------------------------------------------ context & interpretation
def row(t=None, d=None, k=None, hl=False):
    a = f'<span class="t">{t}</span>' if t else ''
    b = f'<span class="k">{k}</span>' if k else ''
    return f'<div class="row{" hl" if hl else ""}">{a}{b}<span class="d">{d}</span></div>'

# The quick-look card of each station.
ST = [
 ('سوفوكليس', '<p class="lead">أحد أعظم ثلاثة شعراء تراجيديين في اليونان مع إسخيلوس ويوربيديس. وُلد في كولونوس قرب أثينا، وعاش معظم حياته فيها.</p>'
  '<div class="tiles"><div class="row"><span class="big">123</span><span class="d">مسرحية تقريبًا</span></div><div class="row"><span class="big">+20</span><span class="d">فوزًا بالمركز الأول</span></div><div class="row"><span class="big">406</span><span class="d">ق.م · الوفاة</span></div></div>'
  '<h3>مناصبه في أثينا</h3>' + row(k='443 ق.م', d='وزير خزانة') + row(k='من 441 إلى 440 ق.م', d='قائد عام مع بريكليس')
  + row(k='نحو 420 ق.م', d='قائد عام مع نيكياس') + row(k='عامي 412 و411 ق.م', d='واحد من عشرة مستشارين لإدارة شؤون أثينا')),
 ('العصر الذهبي الأثيني', '<p class="k" style="margin:0;font-size:15px;text-align:center">من 480 إلى 404 ق.م</p>'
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
SHORT = ['سوفوكليس', 'العصر', 'الشخصيات', 'الأسطورة', 'المقطع']
# Short chip label for every heading of the team's file, in order.
CHIPS = [
    ['التعريف', 'حياته الأدبية', 'أشهر مسرحياته', 'مكانته وتأثيره'],
    ['زمن المسرحية', 'العصر الذهبي', 'أبرز الملامح', 'البيئة الفكرية', 'نهاية العصر'],
    ['تمهيد', 'أوديب', 'يوكاستا', 'كريون', 'تيريسياس', 'لايوس'],
    ['الأسطورة كاملة'],
    ['أحداث المقطع', 'الخلفية الدينية', 'سبب الاختيار'],
]
MYTH_STEPS = ['1 · النبوءة', '2 · الطريق', '3 · العرش', '4 · الحقيقة', '5 · العقاب']

ccards, csets, counts = '', '', []
for i, (title, body) in enumerate(ST):
    chapters = []
    for b in CTX[i]:
        if b[0] == 'h':
            chapters.append([b[1], []])
        else:
            chapters[-1][1].append(b)
    assert len(chapters) == len(CHIPS[i]), (i, [c[0] for c in chapters])
    if i == 3:  # the myth: the team's five paragraphs, one per step
        ps_ = chapters[0][1]
        assert len(ps_) == len(MYTH_STEPS)
        chapters[0][1] = [x for step, p in zip(MYTH_STEPS, ps_) for x in (['s', step], p)]
    counts.append(len(chapters) + 1)
    ccards += (f'<article class="card2 dark" data-s="{i}" data-c="0"{"" if i == 0 else " hidden"}><div class="hd"><small>نظرة سريعة</small><h2>{title}</h2></div>'
               f'<div class="bd">{body}<button class="more2" type="button"><span>اقرأ النص الكامل</span>{CHEV_L}</button></div></article>')
    for k, (h, items) in enumerate(chapters, 1):
        inner = ''
        for b in items:
            if b[0] == 'li':
                inner += f'<div class="li2"><b>{E(b[1])}</b><span>{E(b[2])}</span></div>'
            elif b[0] == 's':
                inner += f'<h4>{E(b[1])}</h4>'
            else:
                inner += f'<p>{E(b[1])}</p>'
        ccards += (f'<article class="card2 chap2" data-s="{i}" data-c="{k}" hidden><div class="hd"><small>النص الكامل · {k} من {len(chapters)}</small><h2>{E(h)}</h2></div>'
                   f'<div class="bd">{inner}</div></article>')
    chips = ''.join(f'<button class="wd" type="button">{c}</button>' for c in ['نظرة سريعة'] + CHIPS[i])
    csets += f'<div class="words chipset" role="group" aria-label="أجزاء المحطة"{"" if i == 0 else " hidden"}>{chips}</div>'
spills = ''.join(f'<button class="pl" type="button">{s}</button>' for s in SHORT)
context = f'''{bar2('04', 'السياق والتفسير')}
<nav class="pills p5" id="pills" aria-label="المحطات">{spills}</nav>
<div class="band"><div class="cap" id="cap"></div>{csets}</div>
<div class="deck" id="deck"><div class="sw" id="sw">{ccards}</div></div>
{nav3('team.html', 'فريق العمل')}'''
context_js = '<script>\n' + DECK_JS + '''(function(){
var T=''' + json.dumps([t for t, _ in ST], ensure_ascii=False) + ''',C=''' + json.dumps(counts) + ''',N=C.length,s=0,c=0,$=function(i){return document.getElementById(i)},
 cards=[].slice.call(document.querySelectorAll('.card2')),sets=[].slice.call(document.querySelectorAll('.chipset')),ps=[].slice.call($('pills').children),
 kit=deckKit($('sw'),$('deck'));
function draw(dir){cards.forEach(function(x){x.hidden=!(+x.dataset.s===s&&+x.dataset.c===c)});
 sets.forEach(function(x,i){x.hidden=i!==s;[].forEach.call(x.children,function(b,k){press(b,i===s&&k===c)})});
 ps.forEach(function(b,i){press(b,i===s)});$('cap').textContent='المحطة '+(s+1)+' من '+N+' · '+T[s];
 var start=s===0&&c===0,end=s===N-1&&c===C[s]-1;
 $('pv').setAttribute('aria-disabled',start?'true':'false');$('nx').hidden=end;$('end').hidden=!end;
 $('c1').textContent=(c+1)+' من '+C[s];$('c2').textContent='المحطة '+(s+1)+' من '+N;
 try{history.replaceState(null,'','#s'+(s+1)+'c'+(c+1))}catch(e){}
 if(dir)kit.anim(dir)}
function go(a,b,dir){s=a;c=b;draw(dir)}
function next(){if(c<C[s]-1)go(s,c+1,1);else if(s<N-1)go(s+1,0,1)}
function prev(){if(c>0)go(s,c-1,-1);else if(s>0)go(s-1,C[s-1]-1,-1)}
ps.forEach(function(b,i){b.onclick=function(){go(i,0,i>=s?1:-1)}});
sets.forEach(function(x,i){[].forEach.call(x.children,function(b,k){b.onclick=function(){go(i,k,k>=c?1:-1)}})});
[].forEach.call(document.querySelectorAll('.more2'),function(b){b.onclick=next});
$('nx').onclick=next;$('pv').onclick=prev;kit.keys(next,prev);
var m=/^#s([1-5])(?:c(\\d+))?$/.exec(location.hash);if(m){s=+m[1]-1;if(m[2])c=Math.min(C[s],Math.max(1,+m[2]))-1}
draw(1);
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

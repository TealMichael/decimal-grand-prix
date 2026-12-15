"""Touch UI regression with a fixed practice set in disposable, intercepted browser tabs."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright
source=Path(__file__).resolve().parents[1].joinpath('index.html').read_text()
# Substitute the first three questions for testing only. All grading and input code stays intact.
fixed=source.replace('<script>\n(()=>{','''<script>
const realQuestions=GP.questions;
GP.questions=(s,m)=>[GP.divide(1522,2,6),GP.divide(102,2,4),GP.divide(3456,2,9),...realQuestions(s,m).slice(3)];
(()=>{''',1)
assert fixed!=source
url='http://dgp.test/index.html'
def run(p,engine):
    extra={'executable_path':os.environ['CHROME_BIN']} if engine=='chromium' and os.environ.get('CHROME_BIN') else {}
    b=getattr(p,engine).launch(**extra)
    x=b.new_page(viewport={'width':1024,'height':768},has_touch=True)
    errors=[]
    x.on('pageerror',lambda err:errors.append(str(err)))
    x.set_default_timeout(4000)
    x.route('**/*',lambda r:r.fulfill(status=200,body=fixed,content_type='text/html') if r.request.url.startswith(url) else r.abort())
    x.goto(url)
    def btn(a):return x.locator('[data-act="'+a+'"]').first
    def tap(a):btn(a).tap()
    def state():return x.evaluate("JSON.parse(localStorage.getItem('decimal.grandprix.v1'))")
    def w():return state()['work']
    def fill(**values):
        for name,value in values.items():
            tap('field-'+name)
            for d in str(value):tap('key-'+d)
        tap('check')
    def problem(n):assert x.locator('.equation').inner_text().startswith(n)
    def fits():
        x.evaluate('document.fonts.ready')
        assert x.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
        data=x.evaluate("""()=>Array.from(document.querySelectorAll('.boxslot,.given,.factrow,.methodline,.written,.inputs .answerbox,.multiply,.printed'))
          .filter(e=>e.clientWidth && e.scrollWidth>e.clientWidth+3)
          .map(e=>[e.className,e.innerText,e.clientWidth,e.scrollWidth])""")
        assert not data,data
    def rotate():
        for a,b in [(768,1024),(744,1133),(820,1180),(1180,820),(390,844),(1024,768)]:
            x.set_viewport_size({'width':a,'height':b});fits()
    tap('mode-long');tap('start');problem('91.32 ÷ 6')
    assert w()['layout']=='box'
    assert x.locator('.boxcol').count()==4 and x.locator('.written').count()==0
    tap('facts');tap('fact-1')
    assert x.locator('.factrow').count()==10 and btn('fact-1').get_attribute('aria-pressed')=='true'
    assert not w()['fields'] and not w()['ok'] and w()['points']==0
    tap('check')
    assert not any(w()['miss']) and not btn('layout-standard').is_disabled()
    tap('layout-standard');assert x.locator('.longboard').count()==1
    tap('layout-box');tap('fact-1')
    fill(q=1,product=6,rest=3)
    assert w()['step']==1 and w()['circled']==1 and btn('layout-standard').is_disabled()
    assert x.locator('.carryArrow').count()==1 and btn('field-carry').inner_text()=='?'
    assert x.locator('.boxcol.currentbox .given').inner_text()=='1'
    fill(carry=4,q=5,product=30,rest=1)
    assert w()['step']==1 and w()['miss']==[False,False,True,False]
    assert w()['ok']=={'q':True,'product':True,'rest':True}
    old=w();x.reload();assert w()==old and btn('field-q').is_disabled()
    assert btn('fact-1').get_attribute('aria-pressed')=='true'
    tap('check');assert 'Copy just' in x.locator('.feedback').inner_text()
    fill(carry=3)
    assert x.locator('.smallcarry .written').inner_text()=='3'
    assert w()['step']==2
    rotate()
    fill(carry=1,q=2,product=12,rest=1)
    fill(carry=1,q=2,product=12,rest=0)
    fill(answer='15.220')
    assert state()['score']==[3] and w()['done'] and btn('check').count()==0
    assert x.locator('[data-value=q]').all_inner_texts()==['1','5','2','2']
    tap('continue');problem('4.08 ÷ 4')
    tap('layout-standard');x.reload()
    assert w()['layout']=='standard' and x.locator('.longboard').count()==1
    fill(q=1,product=4,rest=0)
    assert 'part' in btn('field-part').get_attribute('data-act')
    # Simulate a version 1.0 save made after completing the first row.
    x.evaluate("""()=>{const s=JSON.parse(localStorage['decimal.grandprix.v1']);
      for(const k of ['method','rule','facts'])delete s[k];
      delete s.work.layout;delete s.work.circled;localStorage['decimal.grandprix.v1']=JSON.stringify(s);
      window.addEventListener('pagehide',e=>e.stopImmediatePropagation(),true)}""")
    x.reload()
    assert x.locator('.longboard').count()==1 and w()['step']==1 and state()['score']==[3]
    tap('settings');tap('rule-box');tap('close')
    assert x.locator('.longboard').count()==1
    fill(part=0,q=0,product=0,rest=0)
    fill(part=8,q=2,product=8,rest=0)
    fill(answer='01.020')
    assert state()['score']==[3,4]
    tap('continue');problem('311.04 ÷ 9')
    assert x.locator('.boxsheet').count()==1 and btn('layout-standard').count()==0
    tap('facts')
    assert x.locator('.starter').count()==1
    fill(carry=3,q=3,product=27,rest=4)
    fill(carry=4,q=4,product=36,rest=5)
    rotate()
    fill(carry=5,q=5,product=45,rest=5)
    fill(carry=5,q=6,product=54,rest=0)
    fill(answer='34.56')
    assert state()['score']==[3,4,4],state()
    assert not errors,errors
    print('PASS',engine,'touch, facts, carry, hints, reload, v1.0 state, five digits, teacher rule, rotations and scoring',flush=True)
    b.close()
with sync_playwright() as p:
    for engine in ('chromium','webkit'):run(p,engine)

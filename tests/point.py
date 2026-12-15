"""Check decimal-point teaching cues and grading in isolated, local browser pages.

Pass the previous index.html as an optional argument to run an actual v1.1 save migration.
"""
import os, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

here=Path(__file__).resolve().parents[1]
url='http://decimal.test/'
def fixtures(path):
    src=path.read_text()
    script="""<script>
const formerQuestions=GP.questions;
GP.questions=(seed,mode)=>[GP.power(327,0,2,2),GP.power(84,2,3,1),GP.power(3052,1,1,2),...formerQuestions(seed,mode).slice(3)];
(()=>{
"""
    page=src.replace('<script>\n(()=>{\n',script,1)
    assert page!=src
    return page
current=fixtures(here/'index.html')
previous=fixtures(Path(sys.argv[1])) if len(sys.argv)>1 else None
def run(p,engine):
    extra={'executable_path':os.environ['CHROME_BIN']} if engine=='chromium' and os.environ.get('CHROME_BIN') else {}
    b=getattr(p,engine).launch(**extra)
    errors=[]
    x=b.new_page(viewport={'width':1024,'height':768},has_touch=True,reduced_motion="reduce")
    x.set_default_timeout(4500)
    source=current
    x.route('**/*',lambda r:r.fulfill(body=source,content_type='text/html') if r.request.url.startswith(url) else r.abort())
    x.on('pageerror',lambda e:errors.append(str(e)))
    def read():return x.evaluate("JSON.parse(localStorage.getItem('decimal.grandprix.v1'))")
    def tap(a):x.locator('[data-act="'+a+'"]').first.tap()
    def step(v):tap('select-'+v);tap('check')
    def final(ans):
        for digit in ans:tap('key-'+digit)
        tap('check')
    def prompt():return x.locator('.workform h3').inner_text()
    def change(width,height):
        x.set_viewport_size({'width':width,'height':height})
        x.evaluate("document.fonts.ready")
        assert x.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
        assert x.evaluate("Array.from(document.querySelectorAll('.workform h3, .choices button, .equation, .pointmodel')).every(e=>e.scrollWidth<=e.clientWidth+2)")
    x.goto(url)
    tap('mode-power');tap('start')
    for i,(expression,count,place,answer,digit,expected) in enumerate([
        ('327 ÷ 100',2,5,'3.27','7',4),('0.84 ÷ 1,000',3,7,'.000840','8',3),('305.2 ÷ 10',1,4,'30.52','5',4)]):
        assert x.locator('.equation').inner_text()==expression
        assert prompt()=='How many places will the decimal point move?'
        assert x.locator('.decimalmark').count()==1
        step(str(count))
        assert prompt()=='Which way will the decimal point move?'
        assert x.locator('.placechart').count()==0
        assert x.locator('.pointmodel svg').get_attribute('aria-label').startswith('The decimal point starts')
        assert 'left' not in x.locator('.paper').inner_text().lower()
        for wh in [(390,844),(768,1024),(1024,768)]:change(*wh)
        if i==1:
            step('right')
            assert read()['work']['miss']==[False,True,False,False]
            assert read()['work']['points']==1 and read()['work']['step']==1
            hints=[x.locator('.feedback').inner_text()]
            x.reload()
            assert read()['work']['tries']=={'direction':1}
            for _ in range(2):
                tap('check');hints.append(x.locator('.feedback').inner_text())
            assert len(set(hints))==3 and 'left' in hints[2] and all('right' not in h.lower() for h in hints)
        step('left')
        assert 'new place' in prompt() and digit in prompt()
        assert f'{count} place' in x.locator('.note').inner_text()
        assert x.locator('.pcell b:last-child.picked').count()==0
        step(str(place))
        assert x.locator('.pcell b:last-child.picked').inner_text()==digit
        assert prompt()=='What is the quotient?'
        assert '=' not in x.locator('.equation').inner_text()
        final(answer)
        assert read()['work']['points']==expected and read()['work']['done']
        vis=x.locator('.pointmodel svg')
        assert vis.locator('path').count()==count
        assert 'left to make '+answer.rstrip('0').lstrip('0').replace('.00084','0.00084')+'.' in vis.get_attribute('aria-label')
        assert x.locator('[data-act=check]').count()==0
        tap('continue')
    assert read()['score']==[4,3,4]
    if previous:
        # Load the previous release and then reload the exact same origin with the new code.
        for attempt in ('unsubmitted','retry','accepted'):
            source=previous
            tap('settings');tap('reset');tap('erase')
            x.reload();tap('mode-power');tap('start');step('2')
            assert 'digits shift' in prompt()
            if attempt=='unsubmitted':tap('select-right')
            elif attempt=='retry':step('left')
            else:step('right')
            seed=read()['seed']
            source=current;x.reload()
            if attempt!='accepted':
                assert 'decimal point move?' in prompt()
                assert x.locator('.choices [aria-pressed=true]').count()==0
                tap('check')
                assert read()['work']['points']==1 and not any(read()['work']['miss'])
                step('left')
            else:assert 'new place' in prompt()
            assert read()['seed']==seed and read()['work']['points']==2
            step('5');final('3.270')
            assert read()['score']==[4]
            tap('continue')
    assert not errors,errors
    print('PASS',engine,b.version,'327, 0.84, 305.2, corrections, hints, responsive views, legacy save cases',3 if previous else 0,flush=True)
    b.close()
with sync_playwright() as pw:
    for engine in ('chromium','webkit'):run(pw,engine)

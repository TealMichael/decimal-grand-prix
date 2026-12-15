"""Optional test. Run the Streamlit wrapper locally first. No remote connections needed."""
import os,sys
from playwright.sync_api import sync_playwright
url=sys.argv[1] if len(sys.argv)>1 else 'http://127.0.0.1:8765/'
with sync_playwright() as p:
    for engine in ('chromium','webkit'):
        extra={'executable_path':os.environ['CHROME_BIN']} if engine=='chromium' and os.environ.get('CHROME_BIN') else {}
        b=getattr(p,engine).launch(**extra)
        for query,board,choice in [('?method=box','.boxsheet',False),('?method=standard','.longboard',False),('','.boxsheet',True),('?method=other','.boxsheet',True)]:
            errors=[]
            x=b.new_page(viewport={'width':1024,'height':768},has_touch=True)
            x.set_default_timeout(9000)
            x.on('pageerror',lambda err:errors.append(str(err)))
            x.goto(url+query)
            f=x.frame_locator('iframe').last
            def tap(a):f.locator('[data-act="'+a+'"]').first.tap()
            tap('mode-long');tap('start')
            f.locator(board).wait_for()
            assert f.locator('[data-act="layout-standard"]').count()==int(choice)
            initial=f.locator('.equation').inner_text()
            tap('settings')
            assert f.locator('[data-act="rule-box"]').count()==int(choice)
            tap('close')
            if choice:tap('layout-standard');board='.longboard'
            tap('key-1')
            x.reload();f.locator(board).wait_for()
            assert f.locator('.equation').inner_text()==initial
            assert f.locator('.answerbox strong').first.inner_text().strip()=='1'
            assert not errors,errors
            print('PASS',engine,query or 'default','reload',initial, flush=True)
            x.close()
        b.close()

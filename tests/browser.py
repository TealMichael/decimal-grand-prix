"""Browser regression. Uses Playwright, a local page and throwaway browser contexts."""
from playwright.sync_api import sync_playwright
from pathlib import Path
import argparse, os, time, json

parser = argparse.ArgumentParser()
parser.add_argument("--engine", choices=["chromium","webkit"], default="chromium")
parser.add_argument("--mode", choices=["mixed","power","long"], default="mixed")
parser.add_argument("--method", choices=["box","standard"], default=None)
parser.add_argument("--animated",action="store_true")
parser.add_argument("--portrait",action="store_true")
parser.add_argument("--correct",action="store_true",help="make then correct one deliberate error per problem")
parser.add_argument("--screens",default=None)
opts=parser.parse_args()
uri=(Path(__file__).resolve().parents[1]/"index.html").as_uri()
if opts.method: uri+="?method="+opts.method
def play(p):
    launch={}
    if opts.engine=="chromium" and os.getenv("CHROME_BIN"):
        launch["executable_path"]=os.environ["CHROME_BIN"]
    b=getattr(p,opts.engine).launch(**launch)
    dims=(768,1024) if opts.portrait else (1024,768)
    size=dict(zip(("width","height"),dims))
    def tab():
        return b.new_page(viewport=size,has_touch=True,device_scale_factor=1,reduced_motion="no-preference" if opts.animated else "reduce")
    x=tab()
    failures=[]
    def track(page):
        page.on("pageerror",lambda e:failures.append(str(e)))
        page.on("console",lambda c:failures.append(c.text) if c.type=="error" else None)
    track(x)
    x.goto(uri)
    def state():return x.evaluate("JSON.parse(localStorage.getItem('decimal.grandprix.v1'))")
    def tap(a): x.locator('[data-act="'+a+'"]').first.tap(timeout=5000)
    def check(name):
        assert not failures,failures
        x.evaluate("document.fonts.ready")
        oversize=x.evaluate("""() => Array.from(document.querySelectorAll('button,h1,h2,main,.panel,.pname,.tick,.tableline')).filter(el=>el.offsetWidth>0 && el.scrollWidth>el.clientWidth+(el.classList.contains('ones')?5:3)).map(el=>[el.className,el.innerText.slice(0,30),el.scrollWidth,el.clientWidth])""")
        assert x.evaluate("document.documentElement.scrollWidth<=window.innerWidth+1"),name
        assert not oversize,(name,oversize)
        if opts.screens:
            path=Path(opts.screens)/(name+".png")
            if not path.exists():x.screenshot(path=path,full_page=True)
    def reload():
        before=state();x.reload();x.evaluate("document.fonts.ready")
        now=state()
        for k in ["seed","round","phase","score","work","draft","history","levels","record","calls"]:
            assert before[k]==now[k],k
    print(b.version,opts,flush=True)
    check("home")
    tap("help");tap("close");tap("nextTeam");tap("color-3")
    x.locator("#pilot").select_option("4"); tap("mode-"+opts.mode)
    tap("settings");tap("exp");tap("close");tap("start")
    assert state()["driver"]==4 and state()["color"]==3 and state()["team"]==1
    tap("check")
    assert not any(state()["work"]["miss"])
    check("blank")
    # Fast DOM clicks still go through all input handlers and grading. Other actions use touch.
    step=r"""deliberate => {
      const get=()=>JSON.parse(localStorage.getItem('decimal.grandprix.v1')),s=get(),
        q=GP.questions(s.seed,s.mode)[s.score.length],w=s.work,expected=GP.expected(q,w);
      function click(a){
        const el=document.querySelector('button[data-act="'+a+'"]:not(:disabled)');
        if(!el)throw Error("No button "+a);
        el.click();
      }
      for(let [k,v] of Object.entries(expected)){
        if(w.ok[k])continue;
        if(deliberate&&k===Object.keys(expected)[0])v=k==='count'?(v==='1'?'2':'1'):String((Number(v)+1)%10);
        if(['count','place','direction'].includes(k)){
          click('select-'+v);
        }else{
          click('field-'+k);
          if(k==='answer')v=(v.startsWith('0.')?v.slice(1):'0'+v)+(v.includes('.')?'0':'.0');
          for(const digit of v)click('key-'+digit);
        }
      }
      click('check');return get().work;
    }"""
    calls=[['attack','stay','steady'],['steady','pit','attack'],['save','pit','save'],['save','stay','attack'],['attack','pit','steady'],['steady','stay','save'],['attack','pit','attack']]
    race_secs=[]
    for rd in range(7):
        assert state()["round"]==rd and state()["phase"]=="math"
        for j in range(3):
            if rd==0:check("math"+str(j))
            if opts.correct:
                w=x.evaluate(step,True)
                assert w['step']==0 and sum(w["miss"])==1
                if rd==0 and j==0:
                    check("miss");reload()
                    for _ in range(2): tap("check")
                    assert max(state()["work"]["tries"].values())==3
            for _ in range(7):
                w=x.evaluate(step,False)
                if w['done']:break
                if rd==1 and j==0 and w['step']==1:reload()
                if rd==0:check("row"+str(w["step"])+"_"+str(j))
            assert w["done"] and w["points"]==4-int(opts.correct),w
            if rd==0 and j==0:reload()
            tap("continue")
        check("garage")
        if rd==0:
            for i in range(4):tap('inc-'+str(i))
            assert state()["draft"]==[1]*4
            tap("dec-1");reload();tap("undo")
            assert state()["draft"]==[0]*4
        tap("auto")
        assert sum(state()["draft"])==12-3*int(opts.correct)
        check("tuned")
        tap("launch")
        then=time.monotonic()
        if opts.animated:
            x.wait_for_timeout(520)
            assert float(x.locator('#clock').inner_text().split()[0])>0
            if rd==0:
                tap("pause")
                before=x.locator('#clock').inner_text()
                x.wait_for_timeout(240)
                assert before==x.locator('#clock').inner_text()
                tap("close");x.wait_for_timeout(420);reload()
                assert state()["clock"]>0
            check("track"+str(rd))
        else:
            assert x.locator('#livechip').inner_text()=='PAUSED'
        for i,cmd in enumerate(calls[rd]):
            x.locator(f'[data-act="call-{cmd}"]').wait_for(timeout=26000)
            assert x.locator('.rec').count()==1
            if rd==2 and i==1:reload()
            assert state()['calls']==calls[rd][:i]
            assert x.locator('.tick').count()==8
            assert x.evaluate("""() => {const s=JSON.parse(localStorage['decimal.grandprix.v1']),cars=GP.run(s.seed,s.round,s.levels,s.calls),order=GP.snapshot(cars,s.clock);
              return document.querySelector('#pos').textContent==='P'+(1+order.findIndex(c=>c.id===0))&&
                [...document.querySelectorAll('.tick .driver b')].every((b,i)=>+b.innerText===[27,14,8,61,95,33,72,46][order[i].id]);}""")
            if rd in [0,4]:check("call"+str(rd)+"_"+str(i))
            tap("call-"+cmd)
        x.locator('[data-act="report"]').wait_for(timeout=26000)
        race_secs.append(round(time.monotonic()-then,2))
        tap("report");check("report")
        s=state();h=s["history"][rd]
        assert h["calls"]==calls[rd] and (h["pit"]>0)==('pit' in calls[rd])
        assert abs(sum(h["laps"])-h["finish"])<1e-8 and h["order"][h["rank"]-1]==0
        assert abs(h["points"]-[12,9,7,5,4,3,2,1][h["rank"]-1])<1e-7
        print("round",rd+1,"rank",h["rank"],"race clock",round(max(h["clock"]),2),"wall seconds including test actions",race_secs[-1],flush=True)
        if rd==0:
            reload();tap('standings');check('dash')
            x.locator("summary").first.tap();tap('close')
        tap("advance")
    reload();check('champ')
    s=state()
    assert s["phase"]=="champ" and len(s["history"])==7 and len(s['score'])==21
    assert sum(s['levels'])==sum(s["score"])==84-int(opts.correct)*21
    assert x.evaluate("""()=>{let s=JSON.parse(localStorage["decimal.grandprix.v1"]);return [...document.querySelectorAll('.tableline strong')].every((e,i)=>+e.innerText===GP.standings(s.history)[i].points)}""")
    tap("restart");tap("close")
    assert state()["phase"]=="champ"
    tap('restart');tap('erase');assert state()["phase"]=="setup" and not state()["score"]
    x.close();x=tab();track(x)
    x.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw Error('blocked')}})")
    x.goto(uri)
    tap("mode-power");tap("start");tap("select-1");tap("check")
    assert "Session only" in x.inner_text("body")
    assert not failures,failures
    print("PASS",s["seed"],sum(s["score"]),[h["rank"] for h in s['history']],flush=True)
    b.close()
with sync_playwright() as p:play(p)

# 北極郵局 自動試玩測試（10 輪）
# 用法：python3 tests/regression_test.py index.html
# 需要 Python 的 playwright 套件和 Chromium。最後一行印出 TOTAL 10 runs; issues: 0 代表全部通過。
import sys, os, random, base64, time, tempfile, pathlib
from playwright.sync_api import sync_playwright
GAME = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'index.html')
OUT = os.path.join(tempfile.gettempdir(), 'xmas_test'); os.makedirs(OUT, exist_ok=True)
print('截圖與分享卡存在：', OUT)
random.seed(7)
ORIG=['tw','jp','kr','sg','th','tr','us','ca','pe','uk','fr','be','eg','au','aq','bo','br','ar','gh','za','mg','nz','it','gr','is']
# None = 點一個預設願望；'' = 測試空白願望會被擋下
WISH=[None,None,'我要聖誕老人','我要一隻袋鼠','想要雪人陪我','我要 Switch','I want rain','<b>XSS</b>&"測試"','','希望明年可以跟家人朋友一起出國玩然後每天都睡到自然醒好不好啦拜託拜託']
runs=[]
with sync_playwright() as p:
    b=p.chromium.launch(); n=0
    # 6 pages: some pages play 2 rounds via 再許一個願望 -> total 10 rounds
    plan=[(1000,2),(390,2),(1000,1),(390,2),(1280,1),(360,2)]
    for w,rounds in plan:
        pg=b.new_page(viewport={'width':w,'height':820 if w>500 else 740})
        errs=[]; pg.on('pageerror',lambda e:errs.append('PAGEERR '+str(e))); pg.on('console',lambda m: m.type=='error' and errs.append('CONSOLE '+m.text))
        pg.goto(pathlib.Path(GAME).as_uri())
        for r in range(rounds):
            n+=1; rec={'run':n,'w':w}; issues=[]
            o=random.choice(ORIG); pg.select_option('#from',o); rec['from']=o
            for _ in range(random.randint(0,3)): pg.click('#more')
            wish=WISH[(n-1)%len(WISH)]
            if wish is None:
                ch=pg.locator('#chips .chip:not(.more)'); ch.nth(random.randrange(ch.count())).click(); wish=pg.input_value('#wish')
            elif wish=='':
                pg.fill('#wish',''); pg.click('#send'); pg.wait_for_timeout(300)
                if not pg.locator('#sLetter.on').count(): issues.append('empty wish advanced')
                wish='我要錢錢'; pg.fill('#wish',wish)
            else: pg.fill('#wish',wish[:40])
            rec['wish']=wish[:40]
            if random.random()<.5: pg.locator('#names .chip').nth(random.randrange(5)).click()
            else: pg.fill('#name','')
            if random.random()<.4:
                pg.click('#drawT'); bb=pg.locator('#cv').bounding_box()
                pg.mouse.move(bb['x']+20,bb['y']+20); pg.mouse.down()
                for i in range(12): pg.mouse.move(bb['x']+20+i*12,bb['y']+20+(i%4)*10)
                pg.mouse.up(); rec['doodle']=True
            pg.click('#send'); pg.wait_for_selector('#sQuiz.on')
            qs=[]
            for i in range(5):
                qs.append(pg.evaluate("document.querySelector('.qq').textContent"))
                if pg.locator('#qBody .opt').count()!=5: issues.append('not 5 options')
                pg.locator('#qBody .opt').nth(random.randrange(5)).click(); pg.wait_for_timeout(1600)
            if len(set(qs))<5: issues.append('repeat question')
            pg.wait_for_selector('#seal'); pg.wait_for_timeout(1300)
            sc=pg.evaluate("document.querySelector('#sc').textContent")
            # mash buttons during flight
            pg.click('#seal')
            caps=set(); t0=time.time()
            while not pg.locator('#go.show').count():
                c=pg.evaluate("document.querySelector('#cap').textContent"); caps.add(c)
                if not c or c=='undefined': issues.append('empty caption')
                pg.wait_for_timeout(250)
                if time.time()-t0>25: issues.append('santa timeout'); break
            rec['caps']=len(caps)
            st=pg.evaluate("document.querySelector('#santaTxt').textContent")
            if 'undefined' in st or 'null' in st: issues.append('santa undefined')
            rec['santa']=st.replace('\n',' / ')[:70]
            pg.click('#go'); pg.wait_for_timeout(500)
            tick=pg.evaluate("document.querySelector('#ticker').textContent")
            pg.wait_for_selector('#result:not([hidden])',timeout=10000); pg.wait_for_timeout(400)
            res=pg.evaluate("document.querySelector('#result').innerText")
            if 'undefined' in res: issues.append('result undefined')
            say=pg.evaluate("document.querySelector('#say').textContent"); rec['courier']=say[:30]
            sign=pg.evaluate("[document.querySelector('#signEmoji').textContent, document.querySelector('#signImg').getAttribute('display')]")
            pg.click('#cardBtn'); pg.wait_for_selector('#modal:not([hidden])',timeout=8000); pg.wait_for_timeout(300)
            src=pg.get_attribute('#cardImg','src') or ''
            if not src.startswith('data:image/png') or len(src)<50000: issues.append('card small/missing')
            open(f'{OUT}/run{n}_card.png','wb').write(base64.b64decode(src.split(',')[1]))
            pg.click('#mclose'); pg.click('#copy'); pg.wait_for_timeout(200)
            pg.screenshot(path=f'{OUT}/run{n}.png')
            rec['issues']=issues+errs; errs.clear(); runs.append(rec)
            print(rec);
            pg.click('#again'); pg.wait_for_timeout(600)
            if not pg.locator('#sLetter.on').count(): print('  !! again did not return to letter')
            if pg.input_value('#wish')!='': print('  !! wish not cleared')
        pg.close()
print('TOTAL', n, 'runs; issues:', sum(len(r['issues']) for r in runs))

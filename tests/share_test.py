# 北極郵局 分享按鈕測試
# 用法：python3 tests/share_test.py index.html
# 在 360、390 寬模擬「支援系統分享的手機」，在 1100 寬模擬「不支援分享的電腦」，各玩一輪到分享卡，檢查：
#   - 手機：「分享圖片」有出現，分享出去的是 1 張 PNG；「分享遊戲連結」分享出去的是遊戲網址（不含圖片）；
#           分享失敗時會有提示；按「分享圖片」不會偷偷改剪貼簿
#   - 電腦：「分享圖片」隱藏；「分享遊戲連結」改成複製網址並提示
#   - 視窗裡的按鈕都在畫面內、文字沒有超出按鈕；送達頁只剩「產生分享卡」「再許一個願望」兩顆按鈕；沒有程式錯誤
# 每個寬度最後一行是 errors: [] 代表通過。分享卡視窗截圖存在系統暫存資料夾的 xmas_test/modal_寬度.png
import os, sys, tempfile, pathlib
from playwright.sync_api import sync_playwright
G = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'index.html')
URL = 'https://jjss-c.github.io/arctic-post/'
D = os.path.join(tempfile.gettempdir(), 'xmas_test'); os.makedirs(D, exist_ok=True)
MOCK = """window.__shared=[];
Object.defineProperty(navigator,'canShare',{value:d=>!!(d&&d.files&&d.files.length)});
Object.defineProperty(navigator,'share',{value:async d=>{
  window.__shared.push({files:(d.files||[]).map(f=>f.type), url:d.url||'', text:d.text||''});
  if(window.__fail) throw new DOMException('x','NotAllowedError'); }});"""
def to_card(pg):
    pg.fill('#wish', '我要錢錢'); pg.click('#send'); pg.wait_for_selector('#sQuiz.on')
    for i in range(5): pg.locator('#qBody .opt').nth(0).click(); pg.wait_for_timeout(1600)
    pg.wait_for_selector('#seal'); pg.wait_for_timeout(1300); pg.click('#seal')
    pg.wait_for_selector('#go.show', timeout=30000); pg.click('#go')
    pg.wait_for_selector('#result:not([hidden])'); pg.wait_for_timeout(800)
    pg.click('#cardBtn'); pg.wait_for_selector('#modal:not([hidden])'); pg.wait_for_timeout(400)
with sync_playwright() as p:
    b = p.chromium.launch()
    for w, mobile in [(360, True), (390, True), (1100, False)]:
        ctx = b.new_context(viewport={'width': w, 'height': 740 if w < 500 else 820}, permissions=['clipboard-read', 'clipboard-write'])
        if mobile: ctx.add_init_script(MOCK)
        pg = ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append('PAGEERR ' + str(e)))
        pg.goto(pathlib.Path(G).as_uri()); to_card(pg)
        print(w, '手機（可分享）' if mobile else '電腦（不可分享）')
        print('  分享圖片 visible:', pg.is_visible('#mshare'), '| 分享遊戲連結 visible:', pg.is_visible('#mlink'))
        print('  note:', pg.text_content('#mnote'))
        btns = pg.evaluate("""[...document.querySelectorAll('.mbox .btn')].filter(b=>b.offsetParent).map(b=>{const r=b.getBoundingClientRect();
            return {t:b.textContent, l:Math.round(r.left), r:Math.round(r.right), over:b.scrollWidth>b.clientWidth, out:r.left<0||r.right>innerWidth}})""")
        print('  buttons:', [(x['t'], x['l'], x['r']) for x in btns])
        for x in btns:
            if x['over'] or x['out']: errs.append('button overflow ' + x['t'])
        pg.evaluate("document.querySelector('.mbox .mrow').scrollIntoView()"); pg.screenshot(path=os.path.join(D, f'modal_{w}.png'))
        if mobile:
            if not pg.is_visible('#mshare'): errs.append('share image button hidden on mobile')
            pg.evaluate("navigator.clipboard.writeText('BEFORE')")
            pg.click('#mshare'); pg.wait_for_timeout(300)
            pg.click('#mlink'); pg.wait_for_timeout(300)
            sh = pg.evaluate('window.__shared'); print('  shared:', sh)
            if len(sh) != 2 or sh[0]['files'] != ['image/png'] or sh[1]['files'] or sh[1]['url'] != URL: errs.append('share payload wrong')
            if pg.evaluate('navigator.clipboard.readText()') != 'BEFORE': errs.append('share image changed clipboard')
            pg.evaluate('window.__fail=true'); pg.click('#mshare'); pg.wait_for_timeout(300)
            print('  fail toast:', pg.text_content('#toast'))
            if '沒辦法直接分享' not in pg.text_content('#toast'): errs.append('no toast on share failure')
        else:
            if pg.is_visible('#mshare'): errs.append('share image button visible on desktop')
            pg.click('#mlink'); pg.wait_for_timeout(300)
            clip = pg.evaluate('navigator.clipboard.readText()'); print('  link copied:', clip, '| toast:', pg.text_content('#toast'))
            if clip != URL: errs.append('link not copied on desktop')
        pg.click('#mclose'); pg.wait_for_timeout(300)
        rb = pg.evaluate("[...document.querySelectorAll('#result .btn')].map(b=>b.textContent)")
        if rb != ['產生分享卡', '再許一個願望']: errs.append('result buttons ' + str(rb))
        print('  errors:', errs); ctx.close()
    pg = b.new_page(); pg.goto(pathlib.Path(G).as_uri())
    print('og tags:', pg.evaluate("[...document.querySelectorAll('meta[property^=og],meta[name^=twitter]')].length"))

# 北極郵局 版面檢查：360、390、412 寬的手機和 1100 寬的電腦，各玩一輪
# 用法：python3 tests/layout_check.py index.html
# 用最長的地名（馬達加斯加）、40 字願望、最長署名，每個場景截圖並列出超出框的文字。
# 每行結尾是 [] 代表沒問題；標成 SPAN.pop 的是送達時噴出的 emoji，本來就會飛出畫面，可以忽略。
import sys, os, tempfile, pathlib
from playwright.sync_api import sync_playwright
G=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else 'index.html'); OUT=os.path.join(tempfile.gettempdir(),'xmas_layout'); os.makedirs(OUT,exist_ok=True); print('截圖存在：',OUT)
JS="""() => { const bad=[]; const st=document.querySelector('#stage').getBoundingClientRect();
 document.querySelectorAll('.scene.on *, #result:not([hidden]) *').forEach(el=>{ if(!el.childNodes.length) return; const hasText=[...el.childNodes].some(n=>n.nodeType===3&&n.textContent.trim()); if(!hasText) return;
  const r=el.getBoundingClientRect(); if(!r.width) return; const cs=getComputedStyle(el); if(cs.visibility==='hidden'||cs.opacity==='0') return;
  if(el.scrollWidth>el.clientWidth+2 && cs.overflow!=='visible' && el.tagName!=='TEXTAREA') bad.push('scroll:'+el.tagName+'#'+el.id+' '+el.textContent.slice(0,20));
  if(el.closest('svg')) return;
  if(el.closest('.scene') && (r.left<st.left-1||r.right>st.right+1)) bad.push('out:'+el.tagName+'.'+el.className+' '+el.textContent.slice(0,20)+' '+Math.round(r.left)+'-'+Math.round(r.right));
 }); return bad; }"""
with sync_playwright() as p:
  b=p.chromium.launch()
  for w in [360,390,412,1100]:
    pg=b.new_page(viewport={'width':w,'height':780 if w<500 else 860}); pg.goto(pathlib.Path(G).as_uri())
    pg.select_option('#from','mg'); pg.fill('#wish','希望明年可以跟家人朋友一起出國玩然後每天都睡到自然醒好不好啦拜託拜託'); pg.fill('#name','被鬧鐘打敗365次的人')
    pg.screenshot(path=os.path.join(OUT,f'{w}_1letter.png')); print(w,'letter',pg.evaluate(JS))
    pg.click('#send'); pg.wait_for_selector('#sQuiz.on'); pg.wait_for_timeout(600); pg.screenshot(path=os.path.join(OUT,f'{w}_2quiz.png')); print(w,'quiz',pg.evaluate(JS))
    for i in range(5): pg.locator('#qBody .opt').nth(0).click(); pg.wait_for_timeout(1600)
    pg.wait_for_selector('#seal'); pg.wait_for_timeout(1300); print(w,'score',pg.evaluate(JS)); pg.click('#seal')
    pg.wait_for_timeout(3600); pg.screenshot(path=os.path.join(OUT,f'{w}_3map.png')); print(w,'map',pg.evaluate(JS))
    pg.wait_for_selector('#go.show',timeout=30000); pg.screenshot(path=os.path.join(OUT,f'{w}_4santa.png')); print(w,'santa',pg.evaluate(JS))
    pg.click('#go'); pg.wait_for_timeout(2000); print(w,'run',pg.evaluate(JS))
    pg.wait_for_selector('#result:not([hidden])'); pg.wait_for_timeout(1200); pg.evaluate("document.querySelector('#stage').scrollIntoView()"); pg.screenshot(path=os.path.join(OUT,f'{w}_5run.png')); print(w,'result',pg.evaluate(JS))
    pg.close()

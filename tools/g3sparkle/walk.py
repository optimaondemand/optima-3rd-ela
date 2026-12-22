import asyncio,sys,json
from playwright.async_api import async_playwright
F=sys.argv[1]; W=int(sys.argv[2]) if len(sys.argv)>2 else 1150; SHOT=sys.argv[3] if len(sys.argv)>3 else ''
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':W,'height':860})
    errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
    await pg.goto('http://localhost:8765/'+F); await pg.wait_for_timeout(2800)
    n=0
    for tab in ['warmup','words','reading','assignment']:
      await pg.evaluate(f"switchTab('{tab}')"); await pg.wait_for_timeout(600)
      print('##',tab, 'stepped' if await pg.evaluate(f"!!document.querySelector('#tab-{tab} .os-act')") else 'whole')
      for i in range(60):
        info=await pg.evaluate(f"""(()=>{{const o=document.querySelector('#tab-{tab} .os-act.os-open');
          const s=[...document.querySelectorAll('#tab-{tab} .g3-do')].filter(x=>x.offsetParent)[0];
          const c=[...document.querySelectorAll('.os-count,.os-step')].filter(x=>x.offsetParent).map(x=>x.textContent)[0]||'';
          const t=o?((o.querySelector('.activity-title,.spk-card-title')||{{}}).textContent||o.className).trim().slice(0,28):'-';
          let words=0; if(o) words=[...o.querySelectorAll('p,li,.task-sentence,.q-text,.match-item,.sort-chip,.spotter-sentence,button')].filter(x=>x.offsetParent).map(x=>x.innerText).join(' ').split(/\\s+/).length;
          return [c,t,(s?(s.getAttribute('data-act')||'')+' :: '+s.innerText.replace('What to do:','').trim():'').slice(0,110),words]}})()""")
        print('  ',info)
        if SHOT: 
          n+=1; await pg.screenshot(path=f'{SHOT}-{n:02d}.png')
        ok=await pg.evaluate(f"(()=>{{const b=[...document.querySelectorAll('#tab-{tab} button.os-next')].filter(b=>b.offsetParent)[0]; if(!b) return 0; const t=b.textContent; b.click(); return /Done|Next:\\s*(📖|📬|🔤)|Continue/.test(t)&&!/Next:\\s*(Vocab|Gram|Spell|Mail|My|Pin|What|Manners|Writer|Read)/.test(t)?0:1}})()")
        await pg.wait_for_timeout(450)
        if not ok: break
    print('ERRORS',errs); await b.close()
asyncio.run(main())

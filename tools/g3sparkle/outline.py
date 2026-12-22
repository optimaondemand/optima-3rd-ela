import re,sys,html
s=open(sys.argv[1],encoding='utf-8').read()
s=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S)
def txt(x): return html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',x))).strip()
for tab in re.finditer(r'<div class="tab-panel[^"]*" id="tab-(\w+)">(.*?)(?=<div class="tab-panel|<!-- /tab|$)',s,re.S):
    print('\n#### TAB',tab.group(1))
    body=tab.group(2)
    for a in re.split(r'(?=<div class="activity[ "])',body):
        t=re.search(r'activity-title">(.*?)</div>',a)
        ids=re.findall(r'<(?:textarea|input)[^>]*id="([^"]+)"',a)
        print('-- ACT:',txt(t.group(1)) if t else '(pre)', '| inputs:',ids)
        print('   ',txt(a)[:int(sys.argv[2]) if len(sys.argv)>2 else 900])

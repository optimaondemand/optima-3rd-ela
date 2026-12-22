import re,sys
s=open(sys.argv[1],encoding='utf-8').read()
a=s.index(sys.argv[2]); b=s.index(sys.argv[3],a)
seg=s[a:b]
depth=0
for m in re.finditer(r'<(/?)(div|textarea|button|span|p|h\d|script|ul|ol|li)\b([^>]*)>',seg):
    close=m.group(1)=='/'; tag=m.group(2); attrs=m.group(3)
    if close:
        if tag=='div': depth-=1
        continue
    cls=re.search(r'class="([^"]*)"',attrs); idm=re.search(r'id="([^"]*)"',attrs); on=re.search(r'onclick="([^"(]*)',attrs)
    if tag in('div','textarea','button','script') :
        print('  '*depth+tag+('.'+cls.group(1).replace(' ','.') if cls else '')+('#'+idm.group(1) if idm else '')+(' on:'+on.group(1) if on else ''))
    if tag=='div': depth+=1

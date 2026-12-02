import re, sys
KO=r'[가-힣\)\]’”]'
def fix_text(t):
    t=re.sub(rf'(?<={KO})\.\s+(?=\S)','<br>',t)      # 문장 사이 마침표 → 줄바꿈
    t=re.sub(rf'(?<={KO})\.(?=\s*$)','',t)           # 끝 마침표 삭제
    return t
def fix_attr(t):
    t=re.sub(rf'(?<={KO})\.\s+(?=\S)','&#10;',t)
    t=re.sub(rf'(?<={KO})\.$','',t)
    return t
def transform(html):
    i=html.index('<body'); head,body=html[:i],html[i:]
    parts=re.split(r'(<script.*?</script>|<style.*?</style>)',body,flags=re.S)
    out=[]
    for p in parts:
        if p.startswith('<script') or p.startswith('<style'): out.append(p); continue
        p=re.sub(r'>([^<]+)<',lambda m:'>'+fix_text(m.group(1))+'<',p)
        p=re.sub(r'(data-(?:desc|meta)=")([^"]*)(")',lambda m:m.group(1)+fix_attr(m.group(2))+m.group(3),p)
        out.append(p)
    return head+''.join(out)
if __name__=='__main__':
    for f in sys.argv[1:]:
        s=open(f).read(); n=transform(s); open(f,'w').write(n)

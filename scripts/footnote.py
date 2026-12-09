import os,re,subprocess
A=['يناير','فبراير','مارس','أبريل','مايو','يونيو','يوليو','أغسطس','سبتمبر','أكتوبر','نوفمبر','ديسمبر']
E=['January','February','March','April','May','June','July','August','September','October','November','December']
NA='<p class="small-text footer-note">آخر تحديث: {d} · قد يحصل الموقع على عمولة عند استخدام بعض الروابط المرشدة، دون أي تكلفة إضافية عليك · العروض والقسائم قد تتغير أو تنتهي دون إشعار، وما يظهر في صفحة الدفع هو المرجع · <a href="/editorial-policy/">كيف نتحقق وما لا نؤكده</a></p>'
NE='<p class="small-text footer-note">Last updated: {d} · We may earn a commission when you use some of the links, at no extra cost to you · Offers and coupons can change or expire without notice, and the checkout page is the reference · <a href="/en/editorial-policy/">How we verify, and what we do not confirm</a></p>'
def dt(p):
    return subprocess.run(['git','log','-1','--format=%cs','--',p],capture_output=True,text=True).stdout.strip() or '2026-12-09'
n=0
for r,ds,fs in os.walk('.'):
    if '.git' in r: continue
    for f in fs:
        if not f.endswith('.html'): continue
        p=os.path.join(r,f); s=open(p,encoding='utf-8').read()
        if 'class="site-footer"' not in s or 'footer-note' in s or '</footer>' not in s: continue
        en=bool(re.search(r'<html[^>]*lang="en"',s)); y,m,dd=dt(p).split('-')
        t='%d %s %s'%(int(dd),(E if en else A)[int(m)-1],y)
        x=(NE if en else NA).format(d=t); j=s.rfind('</footer>')
        open(p,'w',encoding='utf-8').write(s[:j]+x+s[j:]); n+=1
print(n)

# Batch 1: verified price sections for /notta-ai/, /homestyler/, /coursera/, /klook/.
# Prices read from the vendors' own pages on 11 December 2026. Removes itself.
import pathlib

DATE = '11 ديسمبر 2026'

NOTTA = f'''<section class="section" id="pricing">
  <div class="container">
    <h2>الأسعار والخطط</h2>
    <div class="terms-wrap">
      <table class="terms-table">
        <caption>من صفحة أسعار Notta بتاريخ {DATE} مع اختيار الفاتورة السنوية. الصفحة بتعرض خصم 40% على السنوي، والأسعار بالدولار.</caption>
        <thead>
          <tr><th>الخطة</th><th>السعر</th><th>أهم حاجة</th></tr>
        </thead>
        <tbody>
<tr><td><strong>Free</strong></td><td dir="ltr">$0</td><td>120 دقيقة تفريغ شهريًا، و3 دقايق كحد أقصى للمحادثة الواحدة، و50 ملفًا و10 ملخصات ذكاء اصطناعي شهريًا</td></tr>
<tr><td><strong>Pro</strong></td><td>8.17 دولارًا شهريًا، تُدفع <span dir="ltr">$97.99</span> سنويًا</td><td>1,800 دقيقة شهريًا، ولحد 5 ساعات للتسجيل الواحد، و100 ملف و100 ملخص، ومقعد واحد</td></tr>
<tr><td><strong>Business</strong></td><td>16.67 دولارًا شهريًا للمقعد، تُدفع <span dir="ltr">$199.99</span> سنويًا</td><td>تفريغ غير محدود، و200 ملف و200 ملخص لكل حساب، ومقاعد متعددة</td></tr>
<tr><td><strong>Enterprise</strong></td><td>سعر مخصص</td><td>بالتواصل مع فريق المبيعات عندهم</td></tr>
        </tbody>
      </table>
    </div>
    <p class="small-text muted">الإضافات المدفوعة من نفس الصفحة: الترجمة أحادية اللغة 6 دولارات شهريًا بالفاتورة السنوية (10 دولارات شهريًا)، والترجمة ثنائية اللغة 9 دولارات شهريًا بالفاتورة السنوية (15 دولارًا شهريًا)، وNotta Brain Pro بـ93.59 دولارًا في السنة. والأسعار بالدولار وممكن تختلف حسب البلد والعملة، واللي يظهر عند الدفع هو المرجع.</p>
  </div>
</section>

'''

HOMESTYLER = f'''<section class="section" id="pricing">
  <div class="container">
    <h2>الأسعار والخطط</h2>
    <div class="terms-wrap">
      <table class="terms-table">
        <caption>من صفحة أسعار Homestyler بتاريخ {DATE}. الأرقام «من» لأن السعر بيتغير حسب مدة الفاتورة، والصفحة بتعرض خصم 15% على السنوي.</caption>
        <thead>
          <tr><th>الخطة</th><th>السعر</th><th>أهم حاجة</th></tr>
        </thead>
        <tbody>
<tr><td><strong>Basic</strong></td><td>مجاني</td><td>عرض 1K، ومكتبة فيها أكتر من 100 ألف موديل وخامة مجانية</td></tr>
<tr><td><strong>Pro+</strong></td><td>من 6.8 دولار شهريًا</td><td>75 عرضًا بجودة 2K و75 بجودة 4K شهريًا، وإزالة علامة Homestyler من الصور، ومعاينة سريعة غير محدودة</td></tr>
<tr><td><strong>Master+</strong></td><td>من 11.8 دولار شهريًا</td><td>عرض 4K غير محدود، وعرض فيديو، وبانوراما 8K و12K، و180 كريدت ذكاء اصطناعي شهريًا</td></tr>
<tr><td><strong>Team</strong></td><td>من 19.9 دولار للمقعد شهريًا</td><td>مساحة تصميم مشتركة، ومكتبة موديلات وخامات للفريق، وإدارة حسابات فرعية، ولوجو على الصور</td></tr>
        </tbody>
      </table>
    </div>
    <p class="small-text muted">الصفحة بتقول إن عرض 4K في الخطة الأساسية بيتشترى كل مرة لوحده، مش داخل في المجاني. وكل خطة أعلى بتشمل اللي قبلها، وفي تفاصيل زي حدود رفع الموديلات والخامات بتختلف بين Pro+ وMaster+، فراجع جدول المقارنة عندهم قبل الدفع.</p>
  </div>
</section>

'''

COURSERA = f'''<section class="section" id="pricing">
  <div class="container">
    <h2>الأسعار والخطط</h2>
    <div class="terms-wrap">
      <table class="terms-table">
        <caption>من صفحة Coursera Plus بتاريخ {DATE}. الأسعار بالدولار، والصفحة نفسها هي المرجع لأن العروض بتتغير.</caption>
        <thead>
          <tr><th>الخطة</th><th>السعر</th><th>أهم حاجة</th></tr>
        </thead>
        <tbody>
<tr><td><strong>Coursera Plus</strong></td><td><span dir="ltr">$59</span> شهريًا، أو <span dir="ltr">$399</span> سنويًا</td><td>وصول لآلاف الدورات وشهادات غير محدودة، وتجربة 7 أيام، واسترداد خلال 14 يومًا على الفاتورة السنوية</td></tr>
<tr><td><strong>دورة أو برنامج فردي</strong></td><td>من <span dir="ltr">$49</span> لـ<span dir="ltr">$79</span> شهريًا حسب الدورة</td><td>شهادة على دورة واحدة، والدفع مرة واحدة للدورة</td></tr>
        </tbody>
      </table>
    </div>
    <p class="small-text muted">الفرق العملي: Plus مناسب لو ناوي تاخد أكتر من دورة في نفس الفترة، والدورة الفردية أرخص لو محتاج دورة واحدة بس. الصفحة بتقول إن الشهادة بتتصدر بعد إتمام الدورة، وإن الشروط ممكن تختلف من برنامج لبرنامج.</p>
  </div>
</section>

'''

KLOOK = f'''<section class="section" id="pricing">
  <div class="container">
    <h2>إزاي بيتحدد السعر</h2>
    <p>Klook مش اشتراك وفيه خطط شهرية؛ هو سوق تذاكر وتجارب، فالسعر بيتحدد لكل نشاط لوحده. اللي يهمك تعرفه قبل الدفع:</p>
    <div class="terms-wrap">
      <table class="terms-table">
        <caption>من مركز المساعدة الرسمي لـ Klook بتاريخ {DATE}.</caption>
        <thead>
          <tr><th>البند</th><th>اللي بتعرفه</th></tr>
        </thead>
        <tbody>
<tr><td><strong>سعر التجربة</strong></td><td>لكل نشاط على حدة، ومفيش خطة شهرية أو اشتراك</td></tr>
<tr><td><strong>وقت تأكيد الحجز</strong></td><td>الأنشطة اللي عليها «تأكيد فوري» بتوصل خلال 5 دقايق، واللي مش فوري من 24 لـ48 ساعة حسب سياسة النشاط</td></tr>
<tr><td><strong>رصيد KlookCash</strong></td><td>بيستخدم كخصم في صفحة الدفع، بشرط وصول رصيدك للحد الأدنى اللي بيحددوه</td></tr>
<tr><td><strong>الإلغاء</strong></td><td>حسب سياسة كل نشاط، ومفيش سياسة إلغاء واحدة للموقع كله</td></tr>
        </tbody>
      </table>
    </div>
    <p class="small-text muted">مفيش جدول أسعار واحد ينفع هنا لأن كل تذكرة سعرها مختلف، وأي رقم واحد هنكتبه هيكون مضلل. اللي بنقدر نأكده هو شروط الحجز والتأكيد والخصم، وهي اللي بتفرق فعلاً قبل ما تدفع.</p>
  </div>
</section>

'''

PATCHES = [
    ('notta-ai/index.html', '<section class="section" id="before">', NOTTA, 'notta'),
    ('homestyler/index.html', '<section class="section" id="why">', HOMESTYLER, 'homestyler'),
    ('coursera/index.html', '<section class="section" id="before">', COURSERA, 'coursera'),
    ('klook/index.html', '<section class="section" id="before">', KLOOK, 'klook'),
]

for path, anchor, block, name in PATCHES:
    p = pathlib.Path(path)
    t = p.read_text(encoding='utf-8')
    assert 'id="pricing"' not in t, f'{name}: already patched'
    assert t.count(anchor) == 1, f'{name}: anchor count {t.count(anchor)}'
    t = t.replace(anchor, block + anchor, 1)
    p.write_text(t, encoding='utf-8')
    print('patched', name, len(t))

pathlib.Path('scripts/batch1_prices.py').unlink()
print('done')

# Builds 10 new programme pages from the Glasseslit template, adds them to
# sitemap.xml and llms.txt, then removes itself.
import json
import pathlib
import re

DATE = '10 ديسمبر 2026'
DATE_EN = '10 December 2026'

STORES = [
    dict(slug='bath-and-body-works-ae', name='Bath & Body Works UAE', langs=['ar'],
         link='https://flcoz.com/g/flhvmfzgg01988290c24138e6e819a/?ulp=https%3A%2F%2Fwww.bathandbodyworks.ae%2F&subid=codewafra-bath-and-body-works-ae',
         sells_ar='الموقع هو متجر باث آند بودي وركس في الإمارات، ويعرض شموعًا ومنتجات عناية بالجسم وصابون يد ومعطرات، بحسب صفحته الرئيسية عند مراجعتنا بتاريخ 10 ديسمبر 2026.',
         check_ar=['الشحن: الموقع يقول إنه يوصل لكل مناطق الإمارات. التوصيل القياسي 35 درهمًا، ومجاني فوق 169 درهمًا، في 1-2 يوم.',
                   'التوصيل في نفس اليوم: 40 درهمًا للطلبات اللي تتعمل قبل 12 الضهر.',
                   'الاستلام من الفرع: متاح للطلبات فوق 49 درهمًا في 1-2 يوم، والمناطق البعيدة 3-5 أيام عمل.',
                   'الشحن خارج الإمارات: صفحة التوصيل تتكلم عن الإمارات فقط، فلو بره الإمارات تحقق من بلد الشحن عند الدفع.'],
         faq_ar=('هل يشحن باث آند بودي وركس إلى السعودية؟',
                 'صفحة التوصيل في الموقع (10 ديسمبر 2026) تقول «نوصل لكل مناطق الإمارات العربية المتحدة»، وتذكر رسوم التوصيل داخل الإمارات فقط: 35 درهمًا قياسي، ومجاني فوق 169 درهمًا، و40 درهمًا للتوصيل في نفس اليوم. ولم نجد فيها أي تأكيد للشحن إلى السعودية، فلم نكتب عنه رقمًا.')),

    dict(slug='sedar', name='Sedar Global', langs=['ar'],
         link='https://grfpr.com/g/271utp80e21988290c2498c772a893/?ulp=https%3A%2F%2Fwww.sedarglobal.com%2F&subid=codewafra-sedar',
         sells_ar='الموقع هو سيدار جلوبال، بائع ستائر وستائر معدنية وورق حائط وأثاث خارجي وأبواب قابلة للطي، بحسب صفحته الرئيسية عند مراجعتنا بتاريخ 10 ديسمبر 2026.',
         check_ar=['التغطية: الموقع يذكر الإمارات والسعودية وعمان وقطر والبحرين ومصر والكويت كدول يخدمها.',
                   'التسليم: الستائر تُصنع حسب المقاس، ومدة التسليم المتوقعة 3-5 أيام عمل بعد التسليم لشركة الشحن، بحسب صفحة الأسئلة الشائعة.',
                   'الدفع: فيزا وماستركارد فقط، والدفع عند الاستلام غير متاح، حسب الصفحة نفسها.',
                   'القياس والتركيب: الخدمة تشمل القياس والتركيب، فاسأل خدمة العملاء عن التفاصيل في بلدك قبل الطلب.'],
         faq_ar=('هل يخدم سيدار جلوبال كل دول الخليج؟',
                 'صفحة الأسئلة الشائعة في الموقع (10 ديسمبر 2026) تذكر تغطية للإمارات والسعودية وعمان وقطر والبحرين ومصر والكويت، وفيها سؤال عن الشراء من خارج الخليج. مدة التسليم المتوقعة 3-5 أيام عمل بعد تصنيع الطلب، والدفع بفيزا أو ماستركارد فقط، والدفع عند الاستلام غير متاح.')),

    dict(slug='dermazone', name='DermaZone', langs=['ar'],
         link='https://bjpql.com/g/03how5od0x1988290c24238e05a71e/?ulp=https%3A%2F%2Fwww.dermazonestore.com%2F&subid=codewafra-dermazone',
         sells_ar='الموقع متجر عربي لمنتجات العناية بالشعر والبشرة والصحة، بحسب صفحته الرئيسية عند مراجعتنا بتاريخ 10 ديسمبر 2026.',
         check_ar=['الشحن داخل الخليج: سياسة الشحن تقول إن التوصيل متاح لدول مجلس التعاون الخليجي، وإن الإمارات والسعودية توصيل محلي.',
                   'الشحن الدولي: للكويت وعمان وقطر والبحرين والعراق والأردن ومصر وباقي الدول، ومدة التوصيل تزيد 10-15 يومًا.',
                   'الجمارك: أي رسوم جمركية على الشحن الدولي يتحملها العميل، حسب السياسة نفسها.',
                   'العنوان: السياسة تقول إنهم لا يعيدون إرسال طلب على عنوان خاطئ على حسابهم، فراجع العنوان قبل الدفع.'],
         faq_ar=('هل يشحن ديرمازون إلى السعودية والإمارات؟',
                 'سياسة الشحن في الموقع (10 ديسمبر 2026) تقول إنهم يوصلون لدول الخليج، وإن الإمارات والسعودية توصيل محلي، وإن الشحن الدولي لباقي الدول — ومنها الكويت وعمان وقطر والبحرين ومصر — بياخد 10-15 يومًا زيادة، وأي جمارك على العميل. ولم نجد في الصفحة رسوم توصيل محددة، فلم نكتب رقمًا.')),

    dict(slug='diesel-uae', name='Diesel UAE', langs=['ar'],
         link='https://bywiola.com/g/idw1vvlz5l1988290c248716e55fa2/?ulp=https%3A%2F%2Fae.diesel.com%2Fae_en&subid=codewafra-diesel-uae',
         sells_ar='الموقع هو متجر ديزل في الإمارات، ويعرض جينز وملابس وأحذية وحقائب وإكسسوارات، بحسب صفحته الرئيسية عند مراجعتنا بتاريخ 10 ديسمبر 2026.',
         check_ar=['الشحن: صفحة الشحن تقول صريح إن الطلبات على الموقع ده بتتسلم داخل الإمارات بس.',
                   'التكلفة: الشحن مجاني لكل الإمارات، والطلب بيتشحن في 1-2 يوم.',
                   'شركة التوصيل: كويك أب، وبيوصلك رقم تتبع على الإيميل.',
                   'الاستلام من الفرع: متاح من فروع مختارة، وتختاره وقت الدفع.'],
         faq_ar=('هل يشحن ديزل إلى السعودية أو الكويت؟',
                 'صفحة الشحن في ae.diesel.com (10 ديسمبر 2026) تقول صريح إن الطلبات على الموقع ده بتتسلم داخل الإمارات بس، وإن الشحن مجاني داخل الإمارات في 1-2 يوم. الشحن لباقي دول الخليج بيتم من مواقع ديزل الإقليمية، فتحقق من بلد الشحن في الفوتر قبل الطلب.')),

    dict(slug='igp', name='IGP', langs=['ar'],
         link='https://tjzuh.com/g/bhq7k7hmcg1988290c240451de8123/?ulp=https%3A%2F%2Fwww.igp.com%2F&subid=codewafra-igp',
         sells_ar='الموقع متجر هدايا أونلاين، بيعرض بوكيهات ورد وتورتات وهدايا مخصصة، وله صفحات تسليم مخصصة للإمارات والسعودية ومصر، بحسب ما شاهدناه بتاريخ 10 ديسمبر 2026.',
         check_ar=['بلد التسليم: الموقع عنده صفحات منفصلة للإمارات والسعودية ومصر، وتختار بلد المستلم قبل ما تختار الهدية.',
                   'التغطية: الموقع يقول إنه بيوصل لأكتر من 200 دولة، وده كلامهم ولم نتحقق منه بنفسنا.',
                   'التوقيت: التوصيل في نفس اليوم متاح في مدن معينة، والتوقيت بيتحدد حسب المدينة والمنتج.',
                   'السعر والشحن: بيتحسبوا وقت الدفع حسب البلد والمنتج، فمفيش رقم ثابت نكتبه هنا.'],
         faq_ar=('هل يشحن IGP إلى الإمارات والسعودية ومصر؟',
                 'الموقع (10 ديسمبر 2026) عنده صفحات تسليم مخصصة للإمارات والسعودية ومصر، وفي صفحة الأسئلة الشائعة بيقول إنه بيوصل لأكتر من 200 دولة، وإن التوصيل الدولي بيتاخد 4-7 أيام عمل. الرسوم بتتحسب حسب البلد والمنتج، فلم نكتب رقمًا.')),

    dict(slug='nubia', name='nubia', langs=['ar'],
         link='https://ziejy.com/g/lh3bbik9ly1988290c24e62ca5e32f/?ulp=https%3A%2F%2Fintl.nubia.com%2F&subid=codewafra-nubia',
         sells_ar='الموقع هو متجر نوبيا العالمي، بيعرض هواتف وأجهزة لوحية وإكسسوارات، بحسب صفحته الرئيسية عند مراجعتنا بتاريخ 10 ديسمبر 2026.',
         check_ar=['الشحن: سياسة الشحن تقول إن المتجر العالمي بيشحن لمصر والكويت وقطر والسعودية والإمارات، ومعاهم دول تانية زي هونج كونج وسنغافورة وتشيلي.',
                   'المدة: من مستودع هونج كونج، 1-3 أيام عمل تحضير و7-10 أيام عمل توصيل.',
                   'التكلفة: الشحن مجاني عند طلب هاتف، حسب الصفحة نفسها.',
                   'الضمان وخدمة ما بعد البيع: بيتحددوا حسب البلد، فاسأل الدعم قبل الشراء.'],
         faq_ar=('هل يشحن نوبيا إلى الخليج ومصر؟',
                 'سياسة الشحن في intl.nubia.com (10 ديسمبر 2026) بتقول إن المتجر العالمي بيشحن لمصر والكويت وقطر والسعودية والإمارات. المدة من مستودع هونج كونج: 1-3 أيام عمل تحضير و7-10 أيام عمل توصيل، والشحن مجاني عند طلب هاتف.')),

    dict(slug='redmagic', name='REDMAGIC', langs=['ar'],
         link='https://yyczo.com/g/qmttmvxh1u1988290c2456637026d8/?ulp=https%3A%2F%2Fglobal.redmagic.gg%2F&subid=codewafra-redmagic',
         sells_ar='الموقع هو متجر ريد ماجيك العالمي لهواتف الألعاب وإكسسواراتها، بحسب صفحته الرئيسية عند مراجعتنا بتاريخ 10 ديسمبر 2026.',
         check_ar=['مصر: المتجر العالمي (global.redmagic.gg) بيشحن لمصر ضمن قائمة الدول.',
                   'الخليج: لمتاجر إقليمية منفصلة — متجر الإمارات بيغطي الإمارات وعمان والبحرين وقطر والكويت، ومتجر الشرق الأوسط بيغطي السعودية.',
                   'الموديل: تأكد إن الموديل بيشتغل على شبكات بلدك وتردداتها قبل الشراء.',
                   'الضمان: بيتحدد حسب المتجر الإقليمي اللي بتشتري منه، فاقرأ صفحة الضمان هناك.'],
         faq_ar=('هل يشحن ريد ماجيك إلى السعودية والإمارات؟',
                 'سياسة الشحن في المتجر العالمي (10 ديسمبر 2026) بتفصّل الدول لكل متجر: المتجر العالمي بيشحن لمصر ودول تانية، ومتجر الإمارات (uae.redmagic.gg) بيغطي الإمارات وعمان والبحرين وقطر والكويت، ومتجر الشرق الأوسط (mea.redmagic.gg) بيغطي السعودية. فالأفضل تختار المتجر الإقليمي لبلدك.')),

    dict(slug='justfashionnow', name='JustFashionNow', langs=['ar'],
         link='https://rzekl.com/g/kmcoj56juv1988290c24608cdf386b/?ulp=https%3A%2F%2Fwww.justfashionnow.com%2F&subid=codewafra-justfashionnow',
         sells_ar='الموقع متجر ملابس نسائية أونلاين بيعرض فساتين وتوبات وملابس كاجوال، بحسب صفحته الرئيسية عند مراجعتنا بتاريخ 10 ديسمبر 2026.',
         check_ar=['الشحن: صفحة الأسئلة الشائعة بتقول إنهم بيشحنوا لأكتر من 10 دول، وبتذكر الإمارات بالاسم.',
                   'التكلفة: بتتحسب حسب الوزن والمسافة، والشحن مجاني فوق 109 دولار.',
                   'المدة: بتظهر عند اختيار طريقة الشحن، فمفيش رقم ثابت نكتبه.',
                   'الجمارك: في دول معينة — زي ألمانيا وإيطاليا وبريطانيا وكندا — ممكن تدفع رسوم أو ضريبة حسب قواعد بلدك.'],
         faq_ar=('هل يشحن JustFashionNow إلى الإمارات؟',
                 'صفحة الأسئلة الشائعة في الموقع (10 ديسمبر 2026) بتقول إنهم بيشحنوا لأكتر من 10 دول، وبتذكر الإمارات بالاسم. الشحن مجاني فوق 109 دولار، والتكلفة بتتحسب حسب الوزن والمسافة، والمدة بتظهر عند اختيار طريقة الشحن.')),

    dict(slug='woodestic', name='Woodestic', langs=['ar', 'en'],
         link='https://naiawork.com/g/do86ucnzhx1988290c24c586cc6aee/?ulp=https%3A%2F%2Fwoodestic.com&subid=codewafra-woodestic',
         sells_ar='الموقع متجر ألعاب خشبية مصنوعة يدويًا، وأشهرها لعبة الكروكينول، بحسب صفحته الرئيسية عند مراجعتنا بتاريخ 10 ديسمبر 2026.',
         sells_en='The site sells handcrafted wooden board games, best known for crokinole, as its homepage showed when we reviewed it on 10 December 2026.',
         check_ar=['الشحن: الموقع بيقول «شحن عالمي» وبيبعت كل ألعابه بـ DHL، وده كلامهم ولم نجد قائمة دول منشورة نتحقق منها.',
                   'الخيارات: DHL Economy Select (حوالي يومين عمل بعد التحضير) أو DHL Express Worldwide (حوالي يوم عمل).',
                   'التكلفة: بتتحسب وقت الدفع حسب وزن الشحنة وعنوان التسليم.',
                   'الجمارك: الشحنة الدولية ممكن يترتب عليها رسوم في بلدك، فراجع قبل الطلب.'],
         check_en=['Shipping: the site says "worldwide shipping" and sends every game set by DHL. That is their wording; we found no published country list to check.',
                   'Options: DHL Economy Select (about 2 business days after processing) or DHL Express Worldwide (about 1 business day).',
                   'Cost: calculated at checkout from the parcel size and weight and your delivery address.',
                   'Customs: an international parcel can carry duties in your country, so check before ordering.'],
         faq_ar=('هل يشحن Woodestic إلى الخليج؟',
                 'صفحة الأسئلة الشائعة في الموقع (10 ديسمبر 2026) بتقول «شحن عالمي» وإنهم بيبعتوا كل ألعابهم بـ DHL لكل بلد بيوصلوا له، مع اختيارين: Economy Select وExpress Worldwide. ومفيش قائمة دول منشورة، فالأفضل تتأكد من بلدك عند الدفع قبل ما تدفع.'),
         faq_en=('Does Woodestic ship to the Gulf?',
                 'The site FAQ (10 December 2026) says worldwide shipping and that every game set goes by DHL to every country they deliver to, with Economy Select or Express Worldwide. No country list is published, so confirm your country at checkout before paying.')),

    dict(slug='noracora', name='Noracora', langs=['ar'],
         link='https://qwpeg.com/g/of8pqgktr21988290c24c8dbeb8f0d/?ulp=https%3A%2F%2Fnoracora.com%2F&subid=codewafra-noracora',
         sells_ar='الموقع متجر ملابس نسائية أونلاين بيعرض فساتين وتوبات وملابس كاجوال، بحسب صفحته الرئيسية عند مراجعتنا بتاريخ 10 ديسمبر 2026.',
         check_ar=['الشحن: قائمة الدول في صفحة الدفع فيها السعودية والإمارات ومصر والكويت وقطر والبحرين وعمان (تحققنا منها 10 ديسمبر 2026).',
                   'المدة: الشحن القياسي 8-14 يوم عمل، زائد 1-2 يوم تحضير.',
                   'التكلفة: بتتحسب حسب الوزن والبلد، والشحن مجاني فوق 89 دولار حسب ما ظهر في السلة.',
                   'الجمارك: في دول معينة ممكن تدفع رسوم أو ضريبة حسب قواعد بلدك.'],
         faq_ar=('هل يشحن Noracora إلى السعودية والإمارات ومصر؟',
                 'قائمة الدول في صفحة الدفع على الموقع (10 ديسمبر 2026) فيها السعودية والإمارات ومصر والكويت وقطر والبحرين وعمان. الشحن القياسي 8-14 يوم عمل مع 1-2 يوم تحضير، والتكلفة بتتحسب حسب الوزن والبلد.')),
]

RELATED_AR_PLACEHOLDER = None

RELATED_AR = ('<p><a class="text-link" href="https://codewafra.com/cartlow/">كود خصم كارتفلو</a> &middot; '
              '<a class="text-link" href="https://codewafra.com/jumbo-ae/">كود خصم جومبو الإمارات</a> &middot; '
              '<a class="text-link" href="https://codewafra.com/the-luxury-closet/">ذا لوكسري كلوزيت</a> &middot; '
              '<a class="text-link" href="https://codewafra.com/bloomingdales-uae/">بلومينغديلز الإمارات</a></p>')
RELATED_EN = ('<p><a class="text-link" href="https://codewafra.com/en/cartlow/">Cartlow</a> &middot; '
              '<a class="text-link" href="https://codewafra.com/en/jumbo-ae/">Jumbo UAE</a> &middot; '
              '<a class="text-link" href="https://codewafra.com/en/the-luxury-closet/">The Luxury Closet</a> &middot; '
              '<a class="text-link" href="https://codewafra.com/en/acer/">Acer</a></p>')


def ar_page(s):
    bullets = ''.join('<li>' + b + '</li>' for b in s['check_ar'])
    return f'''<main id="main">
<section class="hero">
<div class="container">
<p class="eyebrow">CODE WAFRA &middot; {s["name"].upper()}</p>
<h1>كود خصم {s["name"]}</h1>
<p class="hero-description">لا نملك كود خصم متحققاً لـ {s["name"]}. الرابط أدناه يفتح موقع {s["name"]} عبر برنامج الشراكة، والسعر النهائي والشحن تحددها صفحة الموقع.</p>
<div class="offer-card">
<p class="offer-label">الرابط يفتح موقع {s["name"]} عبر برنامج الشراكة</p>
<a class="offer-link" href="{s["link"]}" target="_blank" rel="nofollow sponsored noopener">افتح موقع {s["name"]}</a>
<p class="offer-hint">لا يوجد كود. تحقق من السعر والشحن إلى بلدك قبل الدفع.</p>
<p class="offer-note">إفصاح: قد نحصل على عمولة عند الشراء، دون أي زيادة في السعر عليك.</p>
</div>
</div>
</section>

<section class="section" id="store">
<div class="container">
<h2>ماذا يبيع {s["name"]}</h2>
<p>{s["sells_ar"]}</p>
<p>التفاصيل والأسعار تتغير، والمرجع هو صفحة المنتج داخل الموقع.</p>
</div>
</section>

<section class="section" id="check">
<div class="container">
<h2>ما نفحصه قبل الشراء</h2>
<ol class="steps">{bullets}</ol>
</div>
</section>

<section class="section" id="why">
<div class="container">
<h2>لماذا لا ننشر كودًا</h2>
<p>لا نملك كود خصم متحققًا لـ {s["name"]}، ولا ننشر رقمًا لم نتحقق منه. المواقع التي تطبع كودًا بلا مصدر تخمّن، والكود المرفوض عند الدفع يضيّع وقتك. ما نعرفه أن الرابط يفتح الموقع، وأن أي عرض أو سعر تراه هناك هو عرض الموقع نفسه.</p>
</div>
</section>

<section class="section" id="faq">
<div class="container">
<h2>أسئلة شائعة</h2>
<div class="faq-list"><details><summary>هل يوجد كود خصم لـ {s["name"]}؟</summary><p>لا نملك كودًا متحققًا. الرابط في هذه الصفحة يفتح الموقع، وما يعرضه من أسعار أو عروض هو المرجع.</p></details><details><summary>{s["faq_ar"][0]}</summary><p>{s["faq_ar"][1]}</p></details><details><summary>هل السعر مذكور في هذه الصفحة؟</summary><p>لا نضع سعرًا ثابتًا هنا لأن الأسعار تتغير. السعر الظاهر داخل الموقع عند فتح الرابط هو الصحيح.</p></details></div>
</div>
</section>

<section class="section" id="related">
<div class="container">
<h2>اقرأ أيضًا</h2>
{s.get("related_ar", RELATED_AR)}
<p class="small-text">إفصاح: قد نحصل على عمولة عند الشراء عبر رابط التتبع في هذه الصفحة، وفق شروط برنامج الشراكة، دون أي زيادة في السعر عليك. نحن لا نملك هذه المتاجر ولا نمثلها.</p>
<p class="small-text">آخر مراجعة: {DATE}.</p>
</div>
</section>
</main>'''


def en_page(s):
    bullets = ''.join('<li>' + b + '</li>' for b in s['check_en'])
    return f'''<main id="main">
<section class="hero">
<div class="container">
<p class="eyebrow">CODE WAFRA &middot; {s["name"].upper()}</p>
<h1>{s["name"]} promo code</h1>
<p class="hero-description">We hold no verified {s["name"]} discount code. The link below opens the {s["name"]} site through our partner programme; the final price and shipping are set by the site itself.</p>
<div class="offer-card">
<p class="offer-label">The link opens the {s["name"]} site through our partner programme</p>
<a class="offer-link" href="{s["link"]}" target="_blank" rel="nofollow sponsored noopener">Open the {s["name"]} site</a>
<p class="offer-hint">No code. Check the price and shipping to your country before you pay.</p>
<p class="offer-note">Disclosure: we may earn a commission on a purchase, at no extra cost to you.</p>
</div>
</div>
</section>

<section class="section" id="store">
<div class="container">
<h2>What {s["name"]} sells</h2>
<p>{s["sells_en"]}</p>
<p>Details and prices change; the product page inside the site is the reference.</p>
</div>
</section>

<section class="section" id="check">
<div class="container">
<h2>What we check before buying</h2>
<ol class="steps">{bullets}</ol>
</div>
</section>

<section class="section" id="why">
<div class="container">
<h2>Why we publish no code</h2>
<p>We hold no verified {s["name"]} discount code and we do not publish a number we have not checked. Sites that print a code without a source are guessing, and a rejected code at checkout wastes your time. What we can say is that the link opens the site, and that any offer or price you see there is the site's own.</p>
</div>
</section>

<section class="section" id="faq">
<div class="container">
<h2>Questions</h2>
<div class="faq-list"><details><summary>Is there a {s["name"]} promo code?</summary><p>We hold none that we have verified. The link on this page opens the site, and whatever price or offer it shows is the reference.</p></details><details><summary>{s["faq_en"][0]}</summary><p>{s["faq_en"][1]}</p></details><details><summary>Why is there no price here?</summary><p>We do not put a fixed price on this page because prices change. The price shown inside the site when you open the link is the correct one.</p></details></div>
</div>
</section>

<section class="section" id="related">
<div class="container">
<h2>Related pages</h2>
{s.get("related_en", RELATED_EN)}
<p class="small-text">Disclosure: we may earn a commission on a purchase made through the tracking link on this page, under the partner programme's terms, at no extra cost to you. We do not own or represent these stores.</p>
<p class="small-text">Last reviewed: {DATE_EN}.</p>
</div>
</section>
</main>'''


def ld(faqs):
    obj = {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q,
                           "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
    return '<script type="application/ld+json">\n' + json.dumps(obj, ensure_ascii=False, indent=2) + '\n  </script>'


AR_TITLE = 'كود خصم Glasseslit: نظارات طبية وشمسية'
AR_DESC = 'لا نملك كوداً متحققاً لـ Glasseslit. ما يبيعه المتجر، وأسعار الشحن المعلنة، وما تراجعه قبل طلب النظارات.'
EN_TITLE = 'Glasseslit promo code: what we know'
EN_DESC = 'Glasseslit promo code: we hold no verified code. What the store sells, its published shipping rates, and what to check before ordering glasses.'


def build(s, lang):
    src = 'glasseslit/index.html' if lang == 'ar' else 'en/glasseslit/index.html'
    dst = ('%s/index.html' % s['slug']) if lang == 'ar' else ('en/%s/index.html' % s['slug'])
    t = pathlib.Path(src).read_text(encoding='utf-8')
    if lang == 'ar':
        title = 'كود خصم %s: ما نعرفه' % s['name']
        desc = 'لا نملك كوداً متحققاً لـ %s. ما يبيعه الموقع، ورسوم التوصيل المعلنة، وما نفحصه قبل الشراء.' % s['name']
        t = t.replace(AR_TITLE, title).replace(AR_DESC, desc)
        main = ar_page(s)
        faqs = [('هل يوجد كود خصم لـ %s؟' % s['name'],
                 'لا نملك كودًا متحققًا. الرابط في هذه الصفحة يفتح الموقع، وما يعرضه من أسعار أو عروض هو المرجع.'),
                s['faq_ar'],
                ('هل السعر مذكور في هذه الصفحة؟',
                 'لا نضع سعرًا ثابتًا هنا لأن الأسعار تتغير. السعر الظاهر داخل الموقع عند فتح الرابط هو الصحيح.')]
    else:
        title = '%s promo code: what we know' % s['name']
        desc = 'We hold no verified %s discount code. What the site sells, what to check before buying, and why we publish no code without a source.' % s['name']
        t = t.replace(EN_TITLE, title).replace(EN_DESC, desc)
        main = en_page(s)
        faqs = [('Is there a %s promo code?' % s['name'],
                 'We hold none that we have verified. The link on this page opens the site, and whatever price or offer it shows is the reference.'),
                s['faq_en'],
                ('Why is there no price here?',
                 'We do not put a fixed price on this page because prices change. The price shown inside the site when you open the link is the correct one.')]
    t = t.replace('https://codewafra.com/en/glasseslit/', 'https://codewafra.com/en/%s/' % s['slug'])
    t = t.replace('https://codewafra.com/glasseslit/', 'https://codewafra.com/%s/' % s['slug'])
    t = re.sub(r'<main id="main">.*?</main>', lambda m: main, t, flags=re.S)
    t = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: ld(faqs), t, count=1, flags=re.S)
    assert s['link'] in t, 'link missing: ' + dst
    assert t.count('<main') == 1, 'main count: ' + dst
    assert 'glasseslit' not in t.lower(), 'template text left: ' + dst
    assert t.rstrip().endswith('</html>'), 'page not closed: ' + dst
    p = pathlib.Path(dst)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(t, encoding='utf-8')
    return dst


written = []
for s in STORES:
    for lang in s['langs']:
        written.append(build(s, lang))

sm = pathlib.Path('sitemap.xml').read_text(encoding='utf-8')
add = ''
for s in STORES:
    for lang in s['langs']:
        loc = 'https://codewafra.com/' + (('%s/' % s['slug']) if lang == 'ar' else ('en/%s/' % s['slug']))
        if loc not in sm:
            add += '  <url><loc>%s</loc><lastmod>2026-12-10</lastmod></url>\n' % loc
if add:
    sm = sm.replace('</urlset>', add + '</urlset>')
    pathlib.Path('sitemap.xml').write_text(sm, encoding='utf-8')

ll = pathlib.Path('llms.txt').read_text(encoding='utf-8')
ar_new = ['- [كود خصم %s](https://codewafra.com/%s/) — %s' % (s['name'], s['slug'], s['sells_ar'])
          for s in STORES if 'ar' in s['langs']]
en_new = ['- [%s promo code](https://codewafra.com/en/%s/) — %s' % (s['name'], s['slug'], s['sells_en'])
          for s in STORES if 'en' in s['langs']]
if 'codewafra.com/noracora/' not in ll:
    out = []
    for line in ll.split('\n'):
        out.append(line)
        if line.startswith('- [كود خصم Acer]'):
            out.extend(ar_new)
        if line.startswith('- [Acer promo code]'):
            out.extend(en_new)
    if not any('noracora' in l for l in out):
        out.extend(ar_new)
        out.extend(en_new)
    pathlib.Path('llms.txt').write_text('\n'.join(out), encoding='utf-8')

print('wrote', len(written), 'pages')
pathlib.Path('scripts/pages_new.py').unlink()

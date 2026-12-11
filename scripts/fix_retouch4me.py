# Builds /retouch4me/ (Arabic) and /en/retouch4me/ (English) from existing templates,
# adds sitemap and llms entries, then removes itself.
# Prices read from retouch4.me/pricing on 11 December 2026.
import json, pathlib, re

DATE_AR = '11 ديسمبر 2026'
DATE_EN = '11 December 2026'
LINK = 'https://plrvq.com/g/gp8po8i1u71988290c2445d8e108c6/?ulp=https%3A%2F%2Fretouch4.me%2F&subid=codewafra-retouch4me'
URL_AR = 'https://codewafra.com/retouch4me/'
URL_EN = 'https://codewafra.com/en/retouch4me/'


def ld(faqs):
    obj = {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q,
                           "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
    return '<script type="application/ld+json">\n' + json.dumps(obj, ensure_ascii=False, indent=2) + '\n  </script>'


AR_MAIN = f'''<main id="main">
<section class="hero">
  <div class="container">
    <p class="eyebrow">CODE WAFRA · RETOUCH4ME</p>
    <h1>Retouch4me: إيه هي، والاشتراك ولا البلجنات، وأسعارها</h1>
    <p class="hero-description">لا يوجد كود خصم موثّق لدينا لـ Retouch4me. هذه مراجعة مستقلة: إيه اللي بتعمله، والفرق بين الاشتراك السحابي والبلجنات اللي بتتشترى مرة واحدة، وأسعار الاتنين.</p>
    <div class="offer-card">
      <p class="offer-label">الرابط يفتح موقع Retouch4me عبر رابط الإحالة الخاص بنا</p>
      <a class="offer-link" href="{LINK}" target="_blank" rel="nofollow sponsored noopener">افتح موقع Retouch4me</a>
      <p class="offer-hint">لا يوجد كود. البلجنات بتتشترى مرة واحدة من 145 دولارًا، والاشتراك السحابي يبدأ من 14.08 دولارًا شهريًا بنداء سنوي.</p>
      <p class="offer-note">إفصاح: قد نحصل على عمولة على الاشتراكات التي تأتي من هذا الرابط، دون أي زيادة في السعر عليك.</p>
    </div>
  </div>
</section>

<section class="section" id="what">
  <div class="container">
    <h2>ما هي Retouch4me فعلاً</h2>
    <p>مجموعة بلجنات تنقيح صور بالذكاء الاصطناعي، أشهرها في البورتريه: إزالة العيوب، ودودج آند بيرن، وتوحيد لون البشرة، وتنعيم البشرة، وإزالة الغبار، وتنظيف الخلفية، وتصحيح ألوان، وكمان بلجنات للفيديو. بتشتغل جوه فوتوشوب، وفيه كمان تنقيح سحابي من غير ما تشغّل المعالجة على جهازك.</p>
    <p>فيه أدوات مجانية على الموقع زي Frequency Separation وColor Match المجاني وFree Upscaler، وفيه أدوات تانية مدفوعة زي Apex (بلجن تنقيح شامل بمعاينة لحظية) وArams (فرز ومعالجة دفعات الصور تلقائيًا) ولوحة تحكم لفوتوشوب.</p>
  </div>
</section>

<section class="section" id="which">
  <div class="container">
    <h2>اشتراك سحابي ولا بلجن مرة واحدة؟</h2>
    <p>دي أكتر نقطة بتتلخبط فيها الناس، والفرق بينهم في طريقة الدفع ومكان الشغل:</p>
    <ul>
      <li><strong>البلجنات (دفع مرة واحدة):</strong> بتشتري الباقة مرة واحدة وتفضل معاك، والمعالجة بتحصل على جهازك جوه فوتوشوب. باقة الصور فيها 15 بلجن وبتبدأ من 145 دولارًا، وباقة الفيديو فيها 5 بلجن وبتبدأ من 124 دولارًا.</li>
      <li><strong>الاشتراك السحابي:</strong> بتدفع شهري أو سنوي، ومقابله كريدت تفريغ وكريدت فرز لكل سنة، والمعالجة بتحصل على سيرفراتهم. الكريدت بيتحسب بالسنة مش بالشهر، وده اللي بيخلي الحساب مختلف عن بلجن بتشتريه مرة واحدة.</li>
      <li><strong>الدفع بالاستخدام:</strong> صفحتهم فيها كمان Pay-as-you-go وGeneration Packs، لو محتاج كريدت زيادة من غير ما ترفع الخطة.</li>
    </ul>
    <p>الخلاصة: لو بتشتغل على جهازك وعايز الأداة تفضل ملكك، البلجنات هي الطريقة. لو بتصور كتير وعايز تشتغل من غير ما تحمّل جهازك، أو محتاج فرز تلقائي لدفعات كبيرة، الاشتراك السحابي هو اللي بيغطي ده.</p>
  </div>
</section>

<section class="section" id="pricing">
  <div class="container">
    <h2>أسعار الاشتراك السحابي</h2>
    <div class="terms-wrap">
      <table class="terms-table">
        <caption>من صفحة الأسعار الرسمية بتاريخ {DATE_AR}. الشهري هو السعر لو دفعت شهر بشهر، والسنوي بيتدفع مرة واحدة في السنة.</caption>
        <thead>
          <tr><th>الخطة</th><th>شهري</th><th>سنوي</th><th>الكريدت في السنة</th></tr>
        </thead>
        <tbody>
<tr><td><strong>Start</strong></td><td dir="ltr">$20</td><td>14.08 دولارًا شهريًا، تُدفع <span dir="ltr">$169</span> سنويًا</td><td>2,400 كريدت تفريغ + 108,000 كريدت فرز</td></tr>
<tr><td><strong>Pro</strong></td><td dir="ltr">$35</td><td>24.92 دولارًا شهريًا، تُدفع <span dir="ltr">$299</span> سنويًا</td><td>6,000 كريدت تفريغ + 300,000 كريدت فرز</td></tr>
<tr><td><strong>Business</strong></td><td dir="ltr">$90</td><td>63.25 دولارًا شهريًا، تُدفع <span dir="ltr">$759</span> سنويًا</td><td>18,000 كريدت تفريغ + 1,200,000 كريدت فرز</td></tr>
        </tbody>
      </table>
    </div>
    <p class="small-text muted">الصفحة بتقول إن الدفع السنوي أوفر بحوالي 30%، وإن فيه ضمان استرداد 14 يومًا لو استخدمت لحد 500 كريدت تفريغ. الأرقام بالدولار، وصفحة الدفع هي المرجع.</p>
  </div>
</section>

<section class="section" id="plugins">
  <div class="container">
    <h2>أسعار البلجنات (مرة واحدة)</h2>
    <div class="terms-wrap">
      <table class="terms-table">
        <caption>من نفس الصفحة بتاريخ {DATE_AR}. «من» لأن السعر بيتغير حسب الباقة اللي تختارها.</caption>
        <thead>
          <tr><th>الباقة</th><th>السعر</th><th>اللي فيها</th></tr>
        </thead>
        <tbody>
<tr><td><strong>Photo Plugins</strong></td><td>من <span dir="ltr">$145</span> مرة واحدة</td><td>15 بلجن للصور: <span dir="ltr">Heal, Dodge &amp; Burn, Portrait Volumes, Face Make, Skin Tone, Skin Mask, Mattifying, Eye Vessels, Eye Brilliance, Skin Softening</span>، وإزالة الغبار وتنظيف الخلفية وتصحيح الألوان وغيرها</td></tr>
<tr><td><strong>Video Plugins</strong></td><td>من <span dir="ltr">$124</span> مرة واحدة</td><td>5 بلجن للفيديو: <span dir="ltr">Heal Video, Dodge &amp; Burn Video, Dust Video, Color Match Video, 3D LUT Creator</span></td></tr>
        </tbody>
      </table>
    </div>
    <p class="small-text muted">البلجنات بتشتغل جوه فوتوشوب على جهازك، ومفيش كريدت شهري معاها. بعض الباقات بتبيع البلجنات واحدة واحدة، فالسعر النهائي بيعتمد على اللي تختاره.</p>
  </div>
</section>

<section class="section" id="who">
  <div class="container">
    <h2>لمين تنفع</h2>
    <ul>
      <li><strong>لو بتشتغل على بورتريه كتير:</strong> الأدوات دي اتعملت أصلًا لتنقيح البشرة والملامح بسرعة.</li>
      <li><strong>لو بتصور أفراح ومناسبات:</strong> حجم صور كبير في وقت قصير، والفرز التلقائي بيساعد.</li>
      <li><strong>لو بتصوّر منتجات:</strong> تنظيف الخلفية وإزالة الغبار وتصحيح الألوان بيوفر وقت.</li>
      <li><strong>لو بتشتغل من غير جهاز قوي:</strong> الاشتراك السحابي بيشيل المعالجة من على جهازك.</li>
      <li><strong>لو عايز الأداة تفضل ملكك:</strong> البلجنات دفعة واحدة من غير تجديد.</li>
    </ul>
  </div>
</section>

<section class="section" id="not">
  <div class="container">
    <h2>لمين ما تنفعش</h2>
    <ul>
      <li><strong>لو شغلك مونتاج فيديو أساسًا:</strong> البلجنات هنا للصور والفيديو في نطاق محدود، مش بديل لبرنامج مونتاج.</li>
      <li><strong>لو محتاج تحكم يدوي كامل في كل خطوة:</strong> دي أدوات أتمتة، والنتيجة سريعة لكن مش يدوية.</li>
      <li><strong>لو مش بتستخدم فوتوشوب:</strong> البلجنات بتشتغل جوه فوتوشوب، فراجع التوافق قبل الشراء.</li>
      <li><strong>لو شغلك صور قليلة في الشهر:</strong> البلجنات دفعة واحدة ممكن تكون أوفر من اشتراك سنوي مش هتستخدمه.</li>
    </ul>
  </div>
</section>

<section class="section" id="check">
  <div class="container">
    <h2>قبل ما تدفع: خمسة أشياء</h2>
    <ol class="steps">
      <li>حدد إنت محتاج بلجن ولا اشتراك: البلجنات دفعة واحدة على جهازك، والاشتراك كريدت على السحابة.</li>
      <li>لو هتختار اشتراك، احسب الكريدت السنوي على شغلك الفعلي، لأنه بيتجدد سنويًا.</li>
      <li>جرّب الأدوات المجانية الأول (زي Frequency Separation وColor Match) قبل أي دفع.</li>
      <li>اقرأ شرط ضمان الاسترداد 14 يومًا، وهو مربوط باستخدام لحد 500 كريدت تفريغ.</li>
      <li>راجع التوافق مع إصدار فوتوشوب اللي عندك قبل الشراء.</li>
    </ol>
  </div>
</section>

<section class="section" id="unknown">
  <div class="container">
    <h2>ما لا نؤكده</h2>
    <p>لا نؤكد جودة النتيجة على كل أنواع البشرة والإضاءة، ولا سرعة المعالجة، ولا إن الأداة بتغني عن التنقيح اليدوي. ولا نؤكد سعرًا بعد {DATE_AR}، ولا تفاصيل التحديثات بعد شراء البلجنات. المرجع صفحة الأسعار وصفحة الدفع عندهم.</p>
  </div>
</section>

<section class="section" id="faq">
  <div class="container">
    <h2>أسئلة شائعة</h2>
    <div class="faq-list">{{FAQ}}</div>
  </div>
</section>

<section class="section" id="related">
  <div class="container">
    <h2>اقرأ أيضًا</h2>
    <p class="related-links"><a class="text-link" href="https://codewafra.com/capcut/">CapCut: الأسعار والخطط</a> · <a class="text-link" href="https://codewafra.com/elevenlabs/">ElevenLabs: الأسعار والكريدت</a> · <a class="text-link" href="https://codewafra.com/filmora/">Filmora: الأسعار والخطط</a></p>
    <p class="small-text">إفصاح: هذه الصفحة لا تحمل كود خصم، وتحمل رابط إحالة قد نحصل منه على عمولة على الاشتراكات، دون أي زيادة في السعر عليك. كود وفرة موقع مستقل لا يتبع Retouch4me ولا يمثلها، والعلامات التجارية تعود إلى أصحابها.</p>
    <p class="small-text">آخر مراجعة لهذه الصفحة: {DATE_AR}.</p>
  </div>
</section>
</main>'''

AR_FAQS = [
    ('هل يوجد كود خصم Retouch4me؟',
     'لا يوجد كود خصم موثّق لدينا، ولا ننشر كودًا بلا إثبات. اللي في الصفحة هو الأسعار المعلنة على صفحة الأسعار الرسمية بتاريخ 11 ديسمبر 2026.'),
    ('إيه الفرق بين البلجنات والاشتراك السحابي؟',
     'البلجنات بتتشترى مرة واحدة وتشتغل على جهازك جوه فوتوشوب. الاشتراك السحابي بتدفع فيه شهري أو سنوي، ومقابله كريدت تفريغ وفرز سنوي، والمعالجة بتحصل على سيرفراتهم.'),
    ('كم سعر باقة الصور؟',
     'باقة Photo Plugins فيها 15 بلجن وبتبدأ من 145 دولارًا دفعة واحدة، حسب الصفحة في 11 ديسمبر 2026. وباقة الفيديو فيها 5 بلجن وبتبدأ من 124 دولارًا.'),
    ('كم سعر الاشتراك السحابي؟',
     'Start بـ20 دولارًا شهريًا أو 169 دولارًا في السنة، وPro بـ35 أو 299، وBusiness بـ90 أو 759. والدفع السنوي أوفر بحوالي 30% حسب صفحتهم.'),
    ('هل الكريدت بيتجدد؟',
     'الكريدت في الاشتراك بيتحسب بالسنة، مش بالشهر. فلو شغلك موسمي، احسب الكمية على مدار السنة قبل ما تختار الخطة.'),
    ('هل فيه نسخة تجريبية أو ضمان؟',
     'الصفحة بتذكر ضمان استرداد 14 يومًا لو استخدمت لحد 500 كريدت تفريغ، وفيه أدوات مجانية على الموقع تقدر تجربها قبل أي دفع.'),
    ('هل تحصلون على عمولة من هذه الصفحة؟',
     'نعم، قد نحصل على عمولة على الاشتراكات التي تتم من خلال رابط الإحالة في هذه الصفحة، دون أي زيادة في السعر عليك. ولا يوجد كود خصم في الصفحة.'),
]

EN_MAIN = f'''<main id="main">
<section class="hero">
  <div class="container">
    <p class="eyebrow">CODE WAFRA · RETOUCH4ME</p>
    <h1>Retouch4me: what it is, subscription or plugins, and what they cost</h1>
    <p class="hero-description">We hold no verified discount code for Retouch4me. This is an independent review: what the tools do, the difference between the cloud subscription and the one-time plugins, and what each costs.</p>
    <div class="offer-card">
      <p class="offer-label">The link opens the Retouch4me site through our referral link</p>
      <a class="offer-link" href="{LINK}" target="_blank" rel="nofollow sponsored noopener">Open the Retouch4me site</a>
      <p class="offer-hint">There is no code. One-time plugin bundles start at 145 dollars, and the cloud subscription starts at 14.08 a month billed yearly.</p>
      <p class="offer-note">Disclosure: we may earn a commission on a subscription through this link, at no extra cost to you.</p>
    </div>
  </div>
</section>

<section class="section" id="what">
  <div class="container">
    <h2>What Retouch4me is</h2>
    <p>A set of AI retouching plugins, best known for portrait work: healing, dodge and burn, skin tone evening, skin softening, dust removal, backdrop cleaning and colour correction, plus plugins for video. They run inside Photoshop, and there is also cloud retouching where the processing happens on their servers rather than your machine.</p>
    <p>The site also carries free tools such as Frequency Separation, Color Match and a free upscaler, and paid tools such as Apex (an all-in-one retouching plugin with a live preview), Arams (automatic culling and batch processing) and a Photoshop panel.</p>
  </div>
</section>

<section class="section" id="which">
  <div class="container">
    <h2>Subscription or one-time plugins?</h2>
    <p>This is where most people get stuck, because the two differ in how you pay and where the work runs:</p>
    <ul class="bullets">
      <li><strong>Plugins (pay once):</strong> you buy the bundle once and keep it, and the processing runs on your machine inside Photoshop. The photo bundle holds 15 plugins and starts at 145 dollars; the video bundle holds 5 plugins and starts at 124 dollars.</li>
      <li><strong>Cloud subscription:</strong> you pay monthly or yearly and get retouching credits and culling credits per year, with processing on their servers. The credits are counted per year, not per month, which is what makes the maths different from a one-time plugin.</li>
      <li><strong>Pay as you go:</strong> the same page also lists pay-as-you-go and generation packs, for extra credits without moving up a plan.</li>
    </ul>
    <p>In short: if you work on your own machine and want the tool to be yours, the plugins are the route. If you shoot a lot and want the work off your machine, or need automatic culling for large batches, the cloud subscription is what covers it.</p>
  </div>
</section>

<section class="section" id="pricing">
  <div class="container">
    <h2>Cloud subscription prices</h2>
    <div class="terms-wrap">
      <table class="terms-table">
        <caption>From the official pricing page on {DATE_EN}. Monthly is what you pay month to month; yearly is paid once a year.</caption>
        <thead>
          <tr><th>Plan</th><th>Monthly</th><th>Yearly</th><th>Credits a year</th></tr>
        </thead>
        <tbody>
<tr><td><strong>Start</strong></td><td dir="ltr">$20</td><td>14.08 a month, billed <span dir="ltr">$169</span> a year</td><td>2,400 retouching credits + 108,000 culling credits</td></tr>
<tr><td><strong>Pro</strong></td><td dir="ltr">$35</td><td>24.92 a month, billed <span dir="ltr">$299</span> a year</td><td>6,000 retouching credits + 300,000 culling credits</td></tr>
<tr><td><strong>Business</strong></td><td dir="ltr">$90</td><td>63.25 a month, billed <span dir="ltr">$759</span> a year</td><td>18,000 retouching credits + 1,200,000 culling credits</td></tr>
        </tbody>
      </table>
    </div>
    <p class="small-text muted">The page states the yearly option costs about 30% less, and that there is a 14-day money-back guarantee when you use up to 500 retouching credits. Prices are in US dollars and the checkout page is the reference.</p>
  </div>
</section>

<section class="section" id="plugins">
  <div class="container">
    <h2>Plugin prices (one-time)</h2>
    <div class="terms-wrap">
      <table class="terms-table">
        <caption>From the same page on {DATE_EN}. The figures are "from" prices because they depend on the bundle you pick.</caption>
        <thead>
          <tr><th>Bundle</th><th>Price</th><th>What is in it</th></tr>
        </thead>
        <tbody>
<tr><td><strong>Photo Plugins</strong></td><td>from <span dir="ltr">$145</span> one-time</td><td>15 photo plugins: Heal, Dodge &amp; Burn, Portrait Volumes, Face Make, Skin Tone, Skin Mask, Mattifying, Eye Vessels, Eye Brilliance, Skin Softening, dust removal, backdrop cleaning, colour correction and more</td></tr>
<tr><td><strong>Video Plugins</strong></td><td>from <span dir="ltr">$124</span> one-time</td><td>5 video plugins: Heal Video, Dodge &amp; Burn Video, Dust Video, Color Match Video and 3D LUT Creator</td></tr>
        </tbody>
      </table>
    </div>
    <p class="small-text muted">The plugins run inside Photoshop on your machine, with no monthly credits. Some bundles sell plugins individually, so the final price depends on what you choose.</p>
  </div>
</section>

<section class="section" id="who">
  <div class="container">
    <h2>Who it suits</h2>
    <ul class="bullets">
      <li><strong>Heavy portrait work:</strong> these tools were built for fast skin and feature retouching.</li>
      <li><strong>Weddings and events:</strong> large volumes in little time, where automatic culling helps.</li>
      <li><strong>Product photography:</strong> backdrop cleaning, dust removal and colour matching save time.</li>
      <li><strong>Working on a modest machine:</strong> the cloud subscription moves processing off your computer.</li>
      <li><strong>Wanting to own the tool:</strong> plugins are a single payment with no renewal.</li>
    </ul>
  </div>
</section>

<section class="section" id="not">
  <div class="container">
    <h2>Who it does not suit</h2>
    <ul class="bullets">
      <li><strong>Video editing as your main job:</strong> these are retouching tools, not a video editor.</li>
      <li><strong>Wanting full manual control at every step:</strong> this is automation; fast, not hand-worked.</li>
      <li><strong>Not using Photoshop:</strong> the plugins run inside it, so check compatibility first.</li>
      <li><strong>Only a few images a month:</strong> a one-time plugin can beat a yearly subscription you barely use.</li>
    </ul>
  </div>
</section>

<section class="section" id="check">
  <div class="container">
    <h2>Before you pay: five things</h2>
    <ol class="steps">
      <li>Decide whether you need a plugin or a subscription: one-time on your machine, or credits on their servers.</li>
      <li>If you pick a subscription, size the yearly credits against your real workload, because they are counted per year.</li>
      <li>Try the free tools first, such as Frequency Separation and Color Match.</li>
      <li>Read the 14-day money-back condition; it is tied to using up to 500 retouching credits.</li>
      <li>Check compatibility with the Photoshop version you run.</li>
    </ol>
  </div>
</section>

<section class="section" id="unknown">
  <div class="container">
    <h2>What we do not confirm</h2>
    <p>We do not confirm result quality across skin tones and lighting, processing speed, or that the tools replace manual retouching. We do not confirm any price after {DATE_EN}, nor what future plugin updates include. Their pricing and checkout pages are the reference.</p>
  </div>
</section>

<section class="section" id="faq">
  <div class="container">
    <h2>Frequently asked questions</h2>
    <div class="faq-list">{{FAQ}}</div>
  </div>
</section>

<section class="section" id="related">
  <div class="container">
    <h2>Read next</h2>
    <p class="related-links"><a class="text-link" href="https://codewafra.com/en/invideo/">InVideo prices</a> · <a class="text-link" href="https://codewafra.com/en/wondershare/">Wondershare prices</a> · <a class="text-link" href="https://codewafra.com/en/coursera/">Coursera prices</a></p>
    <p class="small-text">Disclosure: this page carries no discount code, and it carries a referral link from which we may earn a commission on a subscription, at no extra cost to you. Code Wafra is independent and is not affiliated with Retouch4me.</p>
    <p class="small-text">Last reviewed: {DATE_EN}.</p>
  </div>
</section>
</main>'''

EN_FAQS = [
    ('Is there a Retouch4me discount code?',
     'We hold no verified code and publish none without proof. What this page carries is the pricing shown on the official pricing page on 11 December 2026.'),
    ('What is the difference between the plugins and the cloud subscription?',
     'Plugins are a one-time purchase that runs on your machine inside Photoshop. The cloud subscription is paid monthly or yearly, comes with yearly retouching and culling credits, and processes on their servers.'),
    ('How much is the photo bundle?',
     'The Photo Plugins bundle holds 15 plugins and starts at 145 dollars as a one-time payment, per the page on 11 December 2026. The video bundle holds 5 plugins and starts at 124 dollars.'),
    ('How much is the cloud subscription?',
     'Start is 20 dollars a month or 169 a year, Pro is 35 or 299, and Business is 90 or 759. The yearly option is about 30% cheaper according to the page.'),
    ('Do the credits renew?',
     'Credits in the subscription are counted per year, not per month. If your work is seasonal, size the plan across the whole year.'),
    ('Is there a trial or a guarantee?',
     'The page states a 14-day money-back guarantee when you use up to 500 retouching credits, and the site carries free tools you can try before paying.'),
    ('Do you earn a commission from this page?',
     'Yes. We may earn a commission on a subscription through the referral link on this page, at no extra cost to you. There is no discount code on the page.'),
]


def fill(main, faqs):
    return main.replace('{FAQ}', ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faqs))


# ---------- Arabic page from the systeme-io template ----------
t = pathlib.Path('systeme-io/index.html').read_text(encoding='utf-8')
TITLE = 'Retouch4me: الاشتراك ولا البلجنات، وأسعارها | كود وفرة'
DESC = 'أسعار Retouch4me الرسمية في 11 ديسمبر 2026: الاشتراك السحابي بالكريدت، والبلجنات اللي بتتشترى مرة واحدة، والفرق بينهم. لا كود خصم، ورابط إحالة معلن.'
OG = 'Retouch4me: الاشتراك ولا البلجنات وأسعارها'
OGD = 'الفرق بين الاشتراك السحابي والبلجنات، وأسعار الاتنين، ولمين تنفع ومتى لا تنفع.'
subs = [
    (r'<title>.*?</title>', f'<title>{TITLE}</title>'),
    (r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESC}">'),
    (r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{URL_AR}">'),
    (r'<link rel="alternate" hreflang="ar" href="[^"]*">', f'<link rel="alternate" hreflang="ar" href="{URL_AR}">'),
    (r'<link rel="alternate" hreflang="x-default" href="[^"]*">', f'<link rel="alternate" hreflang="x-default" href="{URL_AR}">'),
    (r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{OG}">'),
    (r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{OGD}">'),
    (r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{URL_AR}">'),
    (r'<meta name="twitter:title" content="[^"]*">', f'<meta name="twitter:title" content="{OG}">'),
    (r'<meta name="twitter:description" content="[^"]*">', f'<meta name="twitter:description" content="{OGD}">'),
]
for pat, new in subs:
    t, n = re.subn(pat, lambda m: new, t, count=1)
    assert n == 1, 'ar head field: ' + pat
t, n = re.subn(r'<script type="application/ld\+json">.*?</script>', lambda m: ld(AR_FAQS), t, count=1, flags=re.S)
assert n == 1, 'ar json-ld'
t, n = re.subn(r'<main id="main">.*?</main>', lambda m: fill(AR_MAIN, AR_FAQS), t, count=1, flags=re.S)
assert n == 1, 'ar main'
assert 'Systeme.io' not in t, 'ar template leftover'
assert LINK in t and t.count('terms-table') == 2, 'ar tables'
pathlib.Path('retouch4me').mkdir(exist_ok=True)
pathlib.Path('retouch4me/index.html').write_text(t, encoding='utf-8')
print('wrote retouch4me/index.html', len(t))

# ---------- English page from the en/invideo template ----------
e = pathlib.Path('en/invideo/index.html').read_text(encoding='utf-8')
ETITLE = 'Retouch4me prices: cloud subscription or one-time plugins'
EDESC = 'Retouch4me prices from the official page on 11 December 2026: the credit-based cloud subscription, the one-time plugin bundles, and the difference between them.'
subs_e = [
    (r'<title>.*?</title>', f'<title>{ETITLE}</title>'),
    (r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{EDESC}">'),
    (r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{URL_EN}">'),
    (r'<link rel="alternate" hreflang="en" href="[^"]*">', f'<link rel="alternate" hreflang="en" href="{URL_EN}">'),
    (r'<link rel="alternate" hreflang="ar" href="[^"]*">', f'<link rel="alternate" hreflang="ar" href="{URL_AR}">'),
    (r'<link rel="alternate" hreflang="x-default" href="[^"]*">', f'<link rel="alternate" hreflang="x-default" href="{URL_AR}">'),
    (r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{ETITLE}">'),
    (r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{EDESC}">'),
    (r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{URL_EN}">'),
    (r'<meta name="twitter:title" content="[^"]*">', f'<meta name="twitter:title" content="{ETITLE}">'),
    (r'<meta name="twitter:description" content="[^"]*">', f'<meta name="twitter:description" content="{EDESC}">'),
]
for pat, new in subs_e:
    e, n = re.subn(pat, lambda m: new, e, count=1)
    assert n == 1, 'en head field: ' + pat
e, n = re.subn(r'<script type="application/ld\+json">.*?</script>', lambda m: ld(EN_FAQS), e, count=1, flags=re.S)
assert n == 1, 'en json-ld'
e, n = re.subn(r'<main id="main">.*?</main>', lambda m: fill(EN_MAIN, EN_FAQS), e, count=1, flags=re.S)
assert n == 1, 'en main'
e, n = re.subn(r'<a class="language-link" href="[^"]*" lang="ar">', f'<a class="language-link" href="{URL_AR}" lang="ar">', e, count=1)
assert n == 1, 'en language link'
assert LINK in e and e.count('terms-table') == 2, 'en tables'
pathlib.Path('en/retouch4me').mkdir(exist_ok=True)
pathlib.Path('en/retouch4me/index.html').write_text(e, encoding='utf-8')
print('wrote en/retouch4me/index.html', len(e))

# ---------- sitemap + llms ----------
sm = pathlib.Path('sitemap.xml').read_text(encoding='utf-8')
for u in (URL_AR, URL_EN):
    if u not in sm:
        sm = sm.replace('</urlset>', '  <url><loc>%s</loc><lastmod>2026-12-11</lastmod></url>\n</urlset>' % u)
pathlib.Path('sitemap.xml').write_text(sm, encoding='utf-8')

ll = pathlib.Path('llms.txt').read_text(encoding='utf-8')
entry = '- [كود خصم Retouch4me](https://codewafra.com/retouch4me/) — بلجنات تنقيح صور بالذكاء الاصطناعي، مع الفرق بين الاشتراك السحابي بالكريدت والبلجنات اللي بتتشترى مرة واحدة وأسعار الاتنين.'
if 'codewafra.com/retouch4me/' not in ll:
    out = []
    for line in ll.split('\n'):
        out.append(line)
        if line.startswith('- [كود خصم CapCut]'):
            out.append(entry)
    ll = '\n'.join(out)
pathlib.Path('llms.txt').write_text(ll, encoding='utf-8')

pathlib.Path('scripts/fix_retouch4me.py').unlink()
print('done')

# English price sections for /en/notta-ai/, /en/homestyler/, /en/coursera/, /en/klook/,
# mirroring the Arabic sections published 11 December 2026. Removes itself.
import pathlib

DATE = '11 December 2026'

NOTTA = f'''<section class="section" id="prices">
  <div class="container">
    <h2>Prices</h2>
    <div class="terms-wrap">
      <table class="terms-table">
        <caption>From Notta's pricing page on {DATE} with annual billing selected. The page carried a 40% annual discount, and prices are in US dollars.</caption>
        <thead>
          <tr><th>Plan</th><th>Price</th><th>Main difference</th></tr>
        </thead>
        <tbody>
<tr><td><strong>Free</strong></td><td dir="ltr">$0</td><td>120 transcription minutes a month, up to 3 minutes per conversation, 50 file uploads and 10 AI summaries a month</td></tr>
<tr><td><strong>Pro</strong></td><td>8.17 a month, billed <span dir="ltr">$97.99</span> a year</td><td>1,800 minutes a month, up to 5 hours per recording, 100 uploads and 100 summaries, one seat</td></tr>
<tr><td><strong>Business</strong></td><td>16.67 a month per seat, billed <span dir="ltr">$199.99</span> a year</td><td>Unlimited transcription, 200 uploads and 200 summaries per account, multiple seats</td></tr>
<tr><td><strong>Enterprise</strong></td><td>Custom</td><td>Through their sales team</td></tr>
        </tbody>
      </table>
    </div>
    <p class="small-text muted">Paid add-ons on the same page: monolingual translation at 6 a month billed annually (10 a month otherwise), bilingual transcription and translation at 9 a month billed annually (15 a month otherwise), and Notta Brain Pro at 93.59 a year. Prices are in US dollars and can differ by country and currency; the checkout page is the reference.</p>
  </div>
</section>

'''

HOMESTYLER = f'''<section class="section" id="prices">
  <div class="container">
    <h2>Prices</h2>
    <div class="terms-wrap">
      <table class="terms-table">
        <caption>From Homestyler's pricing page on {DATE}. The figures are "from" prices because they depend on the billing term, and the page carried a 15% annual discount.</caption>
        <thead>
          <tr><th>Plan</th><th>Price</th><th>Main difference</th></tr>
        </thead>
        <tbody>
<tr><td><strong>Basic</strong></td><td>Free</td><td>1K rendering, and a library of more than 100,000 free models and materials</td></tr>
<tr><td><strong>Pro+</strong></td><td>from 6.8 a month</td><td>75 renders at 2K and 75 at 4K a month, Homestyler watermark removed, unlimited speed previews</td></tr>
<tr><td><strong>Master+</strong></td><td>from 11.8 a month</td><td>Unlimited 4K renders, video rendering, 8K and 12K panoramas, 180 AI credits a month</td></tr>
<tr><td><strong>Team</strong></td><td>from 19.9 a month per seat</td><td>Shared design space, a shared model and texture library, sub-account management, your logo on renders</td></tr>
        </tbody>
      </table>
    </div>
    <p class="small-text muted">The page states that 4K rendering on the basic plan has to be bought each time and is not part of the free tier. Each plan includes the one below it, and upload limits for your own models and textures differ between Pro+ and Master+, so check their comparison table before paying.</p>
  </div>
</section>

'''

COURSERA = f'''<section class="section" id="prices">
  <div class="container">
    <h2>Prices</h2>
    <div class="terms-wrap">
      <table class="terms-table">
        <caption>From the Coursera Plus page on {DATE}. Prices are in US dollars and the page itself is the reference, since offers change.</caption>
        <thead>
          <tr><th>Plan</th><th>Price</th><th>Main difference</th></tr>
        </thead>
        <tbody>
<tr><td><strong>Coursera Plus</strong></td><td><span dir="ltr">$59</span> a month, or <span dir="ltr">$399</span> a year</td><td>Access to thousands of courses and unlimited certificates, a 7-day free trial, and a 14-day money-back guarantee on the annual plan</td></tr>
<tr><td><strong>Single course or program</strong></td><td><span dir="ltr">$49</span> to <span dir="ltr">$79</span> a month depending on the course</td><td>A certificate for one course, paid once for that course</td></tr>
        </tbody>
      </table>
    </div>
    <p class="small-text muted">The practical difference: Plus pays off if you plan to take more than one course in the same period, and a single course is cheaper if you need one. The page says a certificate is issued after you complete the course, and that terms can differ from program to program.</p>
  </div>
</section>

'''

KLOOK = f'''<section class="section" id="prices">
  <div class="container">
    <h2>How the price is set</h2>
    <p>Klook is not a subscription and has no monthly plans. It is a marketplace for tickets and experiences, so the price is set activity by activity. What matters before you pay:</p>
    <div class="terms-wrap">
      <table class="terms-table">
        <caption>From Klook's official help centre on {DATE}.</caption>
        <thead>
          <tr><th>Item</th><th>What it means</th></tr>
        </thead>
        <tbody>
<tr><td><strong>The activity price</strong></td><td>Set per activity; there is no monthly plan or subscription</td></tr>
<tr><td><strong>Confirmation time</strong></td><td>Activities marked instant confirmation arrive within 5 minutes; others take 24 to 48 hours depending on the activity's policy</td></tr>
<tr><td><strong>KlookCash</strong></td><td>Used as a discount at checkout, once your balance meets the minimum they set</td></tr>
<tr><td><strong>Cancellation</strong></td><td>Set by each activity; there is no single cancellation policy for the whole site</td></tr>
        </tbody>
      </table>
    </div>
    <p class="small-text muted">No single price table works here, because every ticket costs something different and any one number would mislead. What we can confirm is the booking, confirmation and discount terms, and those are what actually change your decision before you pay.</p>
  </div>
</section>

'''

PATCHES = [
    ('en/notta-ai/index.html', '<section class="section" id="check">', NOTTA, 'en notta'),
    ('en/homestyler/index.html', '<section class="section" id="why">', HOMESTYLER, 'en homestyler'),
    ('en/coursera/index.html', '<section class="section" id="before">', COURSERA, 'en coursera'),
    ('en/klook/index.html', '<section class="section" id="before">', KLOOK, 'en klook'),
]

for path, anchor, block, name in PATCHES:
    p = pathlib.Path(path)
    t = p.read_text(encoding='utf-8')
    assert 'id="prices"' not in t, f'{name}: already patched'
    assert t.count(anchor) == 1, f'{name}: anchor count {t.count(anchor)}'
    t = t.replace(anchor, block + anchor, 1)
    p.write_text(t, encoding='utf-8')
    print('patched', name)

pathlib.Path('scripts/batch1_en.py').unlink()
print('done')

# Adds English price tables to /en/wondershare/ (Filmora + PDFelement) and
# /en/invideo/, matching the Arabic tables published on 11 December 2026.
# Removes itself when done.
import pathlib, re

DATE_EN = '11 December 2026'

WS_SECTION = f'''<section class="section" id="prices">
  <div class="container">
    <h2>Prices</h2>
    <p>Two programs carry most of the company's consumer pricing: Filmora for video editing and PDFelement for PDF work. Both tables below are copied from the official store on {DATE_EN}.</p>

    <h3>Filmora</h3>
    <div class="terms-wrap">
      <table class="terms-table">
        <caption>Filmora, from the official store on {DATE_EN}. The store page carries changing discount badges, so the price you see at checkout can differ by country and currency.</caption>
        <thead>
          <tr><th>Plan</th><th>Price</th><th>Main difference</th></tr>
        </thead>
        <tbody>
<tr><td><strong>Free</strong></td><td dir="ltr">$0</td><td>Basic timeline; exports carry a watermark</td></tr>
<tr><td><strong>Basic</strong></td><td>4.17 a month, billed <span dir="ltr">$49.99</span> a year</td><td>Watermark-free export, 4K export, 100+ advanced features, 500 AI Mate conversations, 1 GB cloud storage</td></tr>
<tr><td><strong>Advanced</strong></td><td>5.00 a month, billed <span dir="ltr">$59.99</span> a year</td><td>Everything in Basic, plus 1,000 AI credits a month and AI feature updates</td></tr>
<tr><td><strong>Premium</strong></td><td>Bundle: Advanced <span dir="ltr">$59.99</span> a year + AI Credits <span dir="ltr">$9.99</span> a month + Creative Assets <span dir="ltr">$99.99</span> a year</td><td>Advanced with extra credits and the creative assets library</td></tr>
<tr><td><strong>Perpetual</strong></td><td><span dir="ltr">$79.99</span> one-time (Windows)</td><td>Perpetual licence, 1,000 one-time credits, updates within Filmora 16</td></tr>
        </tbody>
      </table>
    </div>
    <p class="small-text muted">Two things the store page makes easy to miss. The Creative Assets trial runs 14 days and renews at 19.99 a month unless cancelled, and the software is not included in it. And the perpetual licence lists its updates as "within Filmora 16", so a later major version is not covered by that price.</p>

    <h3>PDFelement</h3>
    <div class="terms-wrap">
      <table class="terms-table">
        <caption>PDFelement for Windows, individuals, on the Cross-platform setting, from the official store on {DATE_EN}. The page carries changing discounts and a Cross-platform / Single-platform toggle.</caption>
        <thead>
          <tr><th>Plan</th><th>Price</th><th>Note</th></tr>
        </thead>
        <tbody>
<tr><td><strong>Yearly</strong></td><td><span dir="ltr">$79.99</span> a year</td><td>Renews automatically; cancel anytime</td></tr>
<tr><td><strong>2-Year</strong></td><td><span dir="ltr">$109.99</span> for two years</td><td>Renews manually</td></tr>
<tr><td><strong>Perpetual</strong></td><td><span dir="ltr">$129.99</span> one-time</td><td>One-time fee, no renewal</td></tr>
        </tbody>
      </table>
    </div>
    <p class="small-text muted">The store shows struck-through list prices (129, 149 and 159) with a changing discount and a "save up to 79%" badge. The figures above are what the Cross-platform tab showed on {DATE_EN}. The perpetual licence covers a given version; major updates after that are not included in that price.</p>
  </div>
</section>

'''

IV_SECTION = f'''<section class="section" id="prices">
  <div class="container">
    <h2>Prices</h2>
    <div class="terms-wrap">
      <table class="terms-table">
        <caption>Per seat, from the official pricing page on {DATE_EN} with annual billing selected. The page carried 50% and 60% discount badges at the time.</caption>
        <thead>
          <tr><th>Plan</th><th>Monthly</th><th>Annual (per seat)</th><th>Credits</th></tr>
        </thead>
        <tbody>
<tr><td><strong>Starter</strong></td><td dir="ltr">$20</td><td dir="ltr">$10/mo = $120/yr</td><td>400 a month</td></tr>
<tr><td><strong>Plus</strong></td><td dir="ltr">$60</td><td dir="ltr">$24/mo = $288/yr</td><td>2,000 a month</td></tr>
<tr><td><strong>Max</strong></td><td dir="ltr">$150</td><td dir="ltr">$60/mo = $720/yr</td><td>5,000 a month</td></tr>
        </tbody>
      </table>
    </div>
    <p class="small-text muted">The price is per seat, not per account, and credits are per seat too. The page's own estimates: 400 credits are about 125 Nano Banana Pro images or about 15 Seedance 2 fast videos, so one video consumes a large share of a month. Starter does not include the Seedance 2.5 and 2.0 models; that access starts on Plus.</p>
  </div>
</section>

'''

# --- /en/wondershare/ ---
w = pathlib.Path('en/wondershare/index.html')
wt = w.read_text(encoding='utf-8')
anchor = '<section class="section" id="plans">'
assert wt.count(anchor) == 1, 'en wondershare anchor missing'
wt = wt.replace(anchor, WS_SECTION + anchor, 1)
w.write_text(wt, encoding='utf-8')
print('patched en/wondershare')

# --- /en/invideo/ ---
i = pathlib.Path('en/invideo/index.html')
it = i.read_text(encoding='utf-8')
anchor_i = '<section class="section" id="check">'
assert it.count(anchor_i) == 1, 'en invideo anchor missing'
it = it.replace(anchor_i, IV_SECTION + anchor_i, 1)

old_lim = ('We do not confirm current pricing, credit allowances, output quality, or that generated video suits your channel. '
           'The site’s pricing page is the reference.')
new_lim = (f'The prices above are copied from the official pricing page on {DATE_EN}, and prices change, so the checkout page is '
           'the reference at the moment of purchase. We do not confirm credit allowances, output quality, or that generated video suits your channel.')
assert it.count(old_lim) == 1, 'en invideo limits sentence missing'
it = it.replace(old_lim, new_lim)

old_li = '<li><strong>Credits.</strong>'
assert it.count(old_li) == 1, 'en invideo bullet anchor missing'
it = it.replace(old_li, '<li><strong>Price per seat.</strong> If your team has more than one seat, multiply the price by the number of seats before comparing plans.</li>' + old_li, 1)
i.write_text(it, encoding='utf-8')
print('patched en/invideo')

pathlib.Path('scripts/patch_en_prices.py').unlink()
print('done')

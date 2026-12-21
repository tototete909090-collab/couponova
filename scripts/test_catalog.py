#!/usr/bin/env python3
"""Focused browser checks for catalog search, layout, and clipboard.

Install Playwright in the test environment, then install its Chromium build
or set CHROME_PATH to the local Chrome executable. Run from any directory.
Set WAFRA_SCREENSHOTS to save visual review evidence.
"""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from urllib.parse import parse_qs, urlsplit
import os

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1]


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *_args):
        pass


def main():
    server = ThreadingHTTPServer(('127.0.0.1', 0), partial(QuietHandler, directory=ROOT))
    Thread(target=server.serve_forever, daemon=True).start()
    base = f'http://127.0.0.1:{server.server_port}'
    screenshots = os.environ.get('WAFRA_SCREENSHOTS')
    if screenshots:
        Path(screenshots).mkdir(parents=True, exist_ok=True)

    def save(page, name):
        if screenshots:
            page.screenshot(path=Path(screenshots) / name, animations='disabled')

    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(executable_path=os.environ.get('CHROME_PATH'))

            def context(width, height=860, **opts):
                ctx = browser.new_context(viewport={'width': width, 'height': height}, **opts)
                # No analytics, ratings, affiliate, media, or other third-party requests.
                ctx.route('**/*', lambda route: route.continue_() if route.request.url.startswith(base + '/') else route.abort())
                return ctx

            for width in (320, 390, 768, 1440):
                ctx = context(width)
                page = ctx.new_page()
                page.goto(base + '/')
                assert page.evaluate('document.documentElement.scrollWidth') == width, width
                assert page.locator('a.language-link').evaluate('''el => {
                  const r = el.getBoundingClientRect();
                  return document.elementFromPoint(r.x+r.width/2, r.y+r.height/2)?.closest('a') === el;
                }'''), width
                if width == 390:
                    save(page, 'wafra-mobile-header.png')
                expect(page.locator('.hstore:visible')).to_have_count(28)
                page.get_by_role('button', name='أرفض').click()
                input_ = page.get_by_role('searchbox')
                # The directory has the authoritative catalog, including names not shown at home.
                input_.fill('cHiCMe')
                expect(page.locator('.hstore:visible')).to_have_count(1)
                expect(page.locator('.hstore:visible')).to_contain_text('ChicMe')
                expect(page.locator('[data-catalog-status]')).to_have_text('نتيجة واحدة')
                input_.fill('Clarks')
                expect(page.locator('.hstore:visible')).to_have_count(0)
                expect(page.locator('[data-catalog-status]')).to_have_text('لا توجد نتائج مطابقة.')
                next_ = page.locator('[data-catalog-next]')
                expect(next_).to_have_attribute('href', '/codes/?q=Clarks')
                if width == 390:
                    input_.evaluate('(e) => e.scrollIntoView({block:"center",behavior:"instant"})')
                    save(page, 'wafra-mobile-home-fallback.png')
                next_.click()
                expect(page.get_by_role('searchbox')).to_have_value('Clarks')
                expect(page.locator('#fashion tbody tr:visible')).to_have_count(1)
                expect(page.locator('#fashion .cnt')).to_have_text('(1)')
                expect(page.locator('#fashion tbody tr:visible')).to_contain_text('Clarks', ignore_case=True)
                expect(page.locator('.language-link')).to_have_attribute('href', '/en/codes/?q=Clarks')
                page.get_by_role('searchbox').fill('')
                expect(page.locator('table.codes tbody tr:visible')).to_have_count(92)
                expect(page.locator('#fashion .cnt')).to_have_text('(18)')
                for store, section in (('clarks', 'fashion'), ('xcite','electronics'),
                                       ('jashanmal','market'), ('gamivo','market'),
                                       ('alibaba','market'), ('lazada','market'), ('noon','market')):
                    expect(page.locator(f'#{section} tbody tr[data-s^="{store} "]')).to_have_count(1)
                page.goto(base + '/en/codes/?q=Acer')
                expect(page.get_by_role('searchbox')).to_have_value('Acer')
                expect(page.locator('.code-row:visible')).to_have_count(1)
                expect(page.locator('.code-row:visible')).to_contain_text('Acer')
                page.get_by_role('searchbox').fill('NL5')
                expect(page.locator('.code-row:visible')).to_have_count(1)
                expect(page.locator('.code-row:visible')).to_contain_text('Nadula')
                page.get_by_role('searchbox').fill('No Such Shop')
                expect(page.locator('.code-row:visible')).to_have_count(0)
                expect(page.locator('[data-catalog-status]')).to_have_text('No matching stores or codes.')
                assert parse_qs(urlsplit(page.locator('.language-link').get_attribute('href')).query) == {'q':['No Such Shop']}
                if width == 1440:
                    save(page, 'wafra-desktop-en-no-results.png')
                page.get_by_role('searchbox').fill('')
                expect(page.locator('.code-row:visible')).to_have_count(26)
                ctx.close()
                print(f'PASS catalog search/layout at {width}px')

            mobile = context(390, height=844, is_mobile=True, has_touch=True,
                             permissions=['clipboard-read','clipboard-write'])
            p = mobile.new_page()
            p.goto(base + '/')
            banner = p.locator('#cwConsent')
            expect(banner).to_be_visible()
            main_code = p.locator('.code-pair-code[data-catalog-copy-code="S4T32"]')
            main_code.focus()
            main_code.press('Enter')
            success = p.locator('.code-pair-code + .catalog-copy-feedback')
            expect(success).to_be_visible()
            expect(success).to_have_text("تم نسخ الرمز")
            assert p.evaluate('navigator.clipboard.readText()') == 'S4T32'
            assert success.bounding_box()['y'] + success.bounding_box()['height'] < banner.bounding_box()['y']
            save(p, 'wafra-mobile-copy-and-consent.png')
            p.goto(base + '/en/')
            p.get_by_role('button', name='Reject').click()
            for shop in ('AliExpress','ChicMe','Eyewa'):
                button = p.get_by_role('button', name=f'Copy {shop} link')
                target = button.locator('..').get_by_role('link').get_attribute('href')
                button.click()
                assert p.evaluate('navigator.clipboard.readText()') == target
            mobile.close()
            print('PASS keyboard copy, exact code and merchant-link clipboard content, consent separation')

            blocked = context(390)
            blocked.add_init_script('''
              Object.defineProperty(navigator, 'clipboard', {value: {writeText: () => Promise.reject(new Error('blocked'))}});
              document.execCommand = () => false;
            ''')
            p = blocked.new_page()
            p.goto(base + '/en/codes/?q=Nadula')
            p.get_by_role('button', name='Copy code NL5').click()
            expect(p.get_by_role('textbox', name='Value to copy manually')).to_have_value('NL5')
            expect(p.locator('.catalog-copy-feedback')).to_contain_text('Could not copy')
            blocked.close()
            print('PASS honest clipboard failure with a selectable fallback')

            nojs = context(390, java_script_enabled=False)
            p = nojs.new_page()
            p.goto(base + '/#stores-20')
            p.get_by_role('searchbox').fill('Clarks')
            p.get_by_role('searchbox').press('Enter')
            p.wait_for_url('**/codes/?q=Clarks')
            expect(p.locator('table.codes tbody tr:visible')).to_have_count(92)
            nojs.close()
            print('PASS native form and browseable catalog without JavaScript')
            browser.close()
    finally:
        server.shutdown()


if __name__ == '__main__':
    main()

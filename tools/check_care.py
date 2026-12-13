"""Serve the repository on localhost port 8211. Run this script with Playwright Chromium from the repository root."""
from playwright.sync_api import sync_playwright
import os
base = os.getenv('BASE', 'http://127.0.0.1:8211')
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'))
    for lang in ['fr', 'en', 'ar', 'nl']:
        c = b.new_context(locale='en-US', viewport={'width': 390, 'height': 844})
        p = c.new_page()
        p.set_default_timeout(10000)
        errors = []
        p.on('pageerror', lambda e: errors.append(str(e)))
        p.on('response', lambda r: errors.append(r.url) if r.status >= 400 else None)
        p.goto(base + ('/' if lang == 'en' else '/' + lang + '/'))
        p.locator('a[href*="/app/"]:visible').first.click()
        p.wait_for_load_state()
        print('Testing', lang)
        assert p.get_attribute('html', 'lang') == lang
        assert p.get_attribute('html', 'dir') == ('rtl' if lang == 'ar' else 'ltr')
        p.click('#startSetup')
        p.wait_for_selector('#v-instellen.on')
        assert p.input_value('#sLang') == lang and p.input_value('#sFLang') == lang
        p.select_option('#sLang', 'nl' if lang != 'nl' else 'fr')
        p.fill('#fName', 'Test family')
        p.evaluate("window.originalSave=Storage.prototype.setItem; Storage.prototype.setItem=()=>{throw new Error('full')}; true")
        p.click('#saveInfo')
        p.wait_for_selector('#storageFailure:visible')
        assert p.url.endswith('#instellen')
        p.evaluate('Storage.prototype.setItem=window.originalSave; true')
        p.click('#saveInfo')
        p.wait_for_selector('#storageFailure', state='hidden')
        p.wait_for_url('**#vandaag')
        p.evaluate('navigator.serviceWorker.ready.then(()=>true)')
        p.wait_for_function('navigator.serviceWorker.controller!==null')
        for selector, preview in [('bookFile', 'bookPrev'), ('msgPhoto', 'msgPrev')]:
            p.set_input_files('#' + selector, 'assets/brand/icon-192.png')
            p.wait_for_function("id=>document.querySelector('#'+id+' img')?.naturalWidth>0", arg=preview)
        c.set_offline(True)
        p.goto(base + '/app/?lang=' + ('ar' if lang != 'ar' else 'nl'))
        assert p.get_attribute('html', 'lang') == lang
        assert p.evaluate("JSON.parse(localStorage.getItem('vmn-v2')).plang") == ('nl' if lang != 'nl' else 'fr')
        assert p.evaluate("JSON.parse(localStorage.getItem('vmn-v2')).name") == 'Test family'
        for route in ['gids', 'muziek', 'meer', 'boek', 'medicatie', 'familie', 'dagboek', 'watnu', 'instellen', 'vandaag']:
            p.evaluate('(route)=>location.hash=route', route)
            p.wait_for_selector('#v-' + route + '.on')
            if route == 'meer':
                p.wait_for_selector('#qr canvas,#qr img', state='attached')
            if route == 'gids':
                assert p.locator('#gids details').count() > 0
            if route == 'muziek':
                assert p.locator('#music').inner_text()
            for w in [320, 390, 768, 1366]:
                p.set_viewport_size(dict(width=w, height=820))
                assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'), (lang, route, w)
        print('done', lang, errors)
        assert not errors
        c.close()

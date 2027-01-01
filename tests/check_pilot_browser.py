"""Offline browser integration test. Optional Playwright + local Chromium.
This tests the review tool, not ChatGPT itself or a classroom."""
from pathlib import Path
import json,tempfile,os
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1]
URL=(R/'pilot/pilot-dashboard.html').as_uri()
with sync_playwright() as p, tempfile.TemporaryDirectory() as td:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_EXECUTABLE') or None,headless=True)
    ctx=browser.new_context(offline=True,accept_downloads=True,viewport={'width':1280,'height':950})
    page=ctx.new_page();errors=[];net=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.goto(URL)
    assert page.locator('.case').count()==16
    assert page.locator('#pending').inner_text()=='61'
    assert page.locator('#blocked').inner_text()=='53'
    assert page.locator('#gate').inner_text().startswith('Classroom-readiness gate: 61')
    print('PASS: initial state / all cases / no pre-passed checks')
    page.select_option('#grade','3PS');assert page.locator('.case').count()==6
    page.select_option('#grade','All grades')
    page.select_option('#P01-0','pass');page.select_option('#P01-1','fail')
    assert page.locator('#passed').inner_text()=='1' and page.locator('#failed').inner_text()=='1'
    assert page.locator('#blocked').inner_text()=='52'
    page.select_option('#filter','fail');assert page.locator('.case').count()==1
    page.select_option('#filter','all');page.reload()
    assert page.locator('#P01-0').input_value()=='pass' and page.locator('#P01-1').input_value()=='fail'
    print('PASS: filtering, statuses, persistence')
    page.select_option('#run','retest');assert page.locator('#passed').inner_text()=='0'
    page.select_option('#P01-0','fail');page.select_option('#P01-1','pass')
    assert page.locator('#gate').inner_text().startswith('Classroom-readiness gate: 60')
    page.select_option('#P01-0','pass')
    assert page.locator('#gate').inner_text().startswith('Classroom-readiness gate: 59')
    print('PASS: independent first/retest, latest failure supersedes earlier pass')
    with page.expect_download() as event:page.locator('#export').click()
    dl=event.value;dest=Path(td)/dl.suggested_filename;dl.save_as(dest)
    d=json.loads(dest.read_text())
    assert d['schema']=='aitadz-skills-pilot-1' and d['runs']['first']['P01'][:2]==['pass','fail'] and d['runs']['retest']['P01'][:2]==['pass','pass']
    print('PASS: actual JSON export with first failure retained')
    bad=Path(td)/'bad.json';bad.write_text('{"schema":"x","runs":{}}')
    page.locator('#file').set_input_files(str(bad));page.wait_for_function("document.getElementById('notice').textContent.includes('Invalid')")
    assert page.locator('#P01-1').input_value()=='pass'
    page.once('dialog',lambda d:d.accept())
    page.locator('#file').set_input_files(str(dest));page.wait_for_function("document.getElementById('notice').textContent.includes('Review loaded')")
    assert page.locator('#P01-0').input_value()=='pass'
    print('PASS: valid import and invalid import leaves results intact')
    page.once('dialog',lambda d:d.dismiss());page.locator('#reset').click();assert page.locator('#P01-0').input_value()=='pass'
    page.once('dialog',lambda d:d.accept());page.locator('#reset').click();assert page.locator('#P01-0').input_value()=='pending'
    assert page.locator('#gate').inner_text().startswith('Classroom-readiness gate: 61')
    print('PASS: reset requires explicit confirmation')
    page.set_viewport_size({'width':390,'height':844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path='/tmp/skills-pilot-mobile.png')
    page.set_viewport_size({'width':1280,'height':950});page.screenshot(path='/tmp/skills-pilot-desktop.png')
    assert not errors and not net,(errors,net)
    print('PASS: mobile width, no JS errors, no network requests')
    browser.close()

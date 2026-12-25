"""Optional REAL browser test; requires Python Playwright and Chromium."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox']);page=browser.new_page(viewport={'width':1380,'height':1035},device_scale_factor=2)
    errors=[];page.on('pageerror',lambda e: errors.append(str(e)));page.goto((root/'index.html').as_uri());page.locator('#prediction').wait_for()
    assert page.locator('#prediction').inner_text()=='1.9993' and page.locator('#actual').inner_text()=='2.1153';assert '0.9532' in page.locator('#chart-metrics').inner_text()
    page.locator('#model').select_option('XGBoost');assert page.locator('#prediction').inner_text()=='2.1510';page.locator('#model').select_option('NGBoost')
    page.locator('#input-Alpha').fill('90');page.get_by_role('button',name='Find stored result').click();assert 'outside archived range' in page.locator('#message').inner_text() and page.locator('#prediction').inner_text()=='—'
    page.locator('#input-Alpha').fill('22');page.get_by_role('button',name='Find stored result').click();assert 'No exact match' in page.locator('#message').inner_text();page.locator('#input-Alpha').fill('21');page.get_by_role('button',name='Find stored result').click();assert page.locator('#prediction').inner_text()=='1.9993'
    page.locator('#nav-data').click();assert page.locator('#sample-dialog').is_visible();page.locator('#sample-filter').select_option('Test');assert page.locator('#sample-rows tr').count()==30;page.get_by_role('button',name='Load sample 2',exact=True).click();assert page.locator('#prediction').inner_text()=='1.9993' and not page.locator('#sample-dialog').is_visible()
    page.locator('#nav-models').click();assert page.locator('#metrics-dialog').is_visible();assert page.locator('#metric-body tr').count()==5;page.locator('#metrics-dialog [data-close]').click()
    assert not errors,errors;assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');assert page.evaluate('Array.from(document.images).every(i=>i.complete&&i.naturalWidth>0)')
    page.screenshot(path=str(root/'TBM_GUI_Actual_Screenshot.png'),full_page=True);page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    browser.close();print('PASS: real browser interaction, visual rendering, screenshot, data dialog, input validation, chart metrics, responsive width.')

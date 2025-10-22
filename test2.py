from playwright.sync_api import sync_playwright
from time import sleep

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto('https://www.fansale.de/tickets/all/taylor-swift/448410/17229936', timeout=60000) # 1 min
    sleep(50)
    
    browser.close()
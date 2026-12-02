import re 
from playwright.sync_api import Page, expect, sync_playwright

# Sets up the playwwright enviorment with sync playwright as a enviorment
with sync_playwright() as p: 

    # chromium launches in chrome with && headless means to wathch what its doing
    browser = p.chromium.launch(headless=False) 

    # pulls up a new tab
    page = browser.new_page()

    # Destinations for the pages
    page.goto("https://www.apple.com/")

    page.get_by_text("shop iphone").click()

    # Logic behind what the bot does
    print(page.title())

    browser.close()

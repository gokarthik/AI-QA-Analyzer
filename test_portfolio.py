# 1. We import the 'sync' (synchronous) version of Playwright. 
# Synchronous means the code runs exactly line-by-line in order.
from playwright.sync_api import sync_playwright

# 2. We use the 'with' statement to start Playwright safely.
# If the script crashes, this ensures Playwright shuts down cleanly.
with sync_playwright() as p:
    
    # 3. We tell Playwright to launch the Chromium (Chrome/Edge) browser engine.
    # headless=False means you will actually see the browser pop up on your screen.
    browser = p.chromium.launch(headless=False)
    
    # 4. We open a new blank tab (a page) inside that browser.
    page = browser.new_page()
    
    # 5. We navigate to your portfolio. Playwright will automatically wait 
    # until the page has fully loaded before moving to the next line.
    page.goto("https://gokarthik.com")
    
    # 6. We extract the title of the website and save it in a variable.
    site_title = page.title()
    
    # 7. We print that title to your terminal so you can see it.
    print("The title of the website is:", site_title)
    
    # 8. We take a screenshot of the loaded page and save it in your folder.
    page.screenshot(path="portfolio_screenshot.png")
    
    # 9. We tell the browser to wait for 3 seconds so you can see it before it closes.
    # (Note: We only use sleep for visual debugging, never in real QA tests!)
    page.wait_for_timeout(3000)
    
    # 10. We cleanly close the browser.
    browser.close()
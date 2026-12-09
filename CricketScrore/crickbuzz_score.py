from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.cricbuzz.com/")
    selector = r"body > div.bg-cbLightGrayish.dark\:bg-cbBkgDark.wb\:max-w-5xl.wb\:mx-auto.wb\:mt-2.wb\:mb-40.page-wrapper > main > div.wb\:h-\[164px\].my-2 > div.carousal-list.w-full.relative.overflow-scroll.cbNoScrollbar.wb\:overflow-hidden > div > div:nth-child(1) > div > div > div > a"
    page.wait_for_selector(selector)
    score = page.inner_text(selector)
    print(score)
    page.screenshot(path="score.png")
    browser.close()
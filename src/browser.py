from playwright.sync_api import sync_playwright


def open_page(url):

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto(url, wait_until="networkidle")

        print("\nPage Title:")
        print(page.title())

        input("\nPress ENTER to close the browser...")

        browser.close()
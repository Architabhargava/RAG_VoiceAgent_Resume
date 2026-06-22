from playwright.sync_api import sync_playwright

def run_verification(page):
    page.goto("http://localhost:8080")
    page.wait_for_timeout(1000)
    record_btn = page.locator("#recordBtn")

    # Check initial
    assert record_btn.get_attribute("aria-pressed") == "false"

    # Check interaction
    box = record_btn.bounding_box()
    page.mouse.move(box["x"] + box["width"]/2, box["y"] + box["height"]/2)
    page.mouse.down()
    page.wait_for_timeout(1000)
    assert record_btn.get_attribute("aria-pressed") == "true"
    assert "Recording" in page.locator("#status").inner_text()

    page.mouse.up()
    page.wait_for_timeout(500)
    assert record_btn.get_attribute("aria-pressed") == "false"

if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=["--use-fake-ui-for-media-stream", "--use-fake-device-for-media-stream"])
        context = browser.new_context(permissions=["microphone"])
        page = context.new_page()
        try:
            run_verification(page)
            print("Verification successful!")
        finally:
            context.close()
            browser.close()

from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
    browser=p.chromium.launch()
    page=browser.new_page()
    errors=[]
    page.on("pageerror",lambda error:errors.append(str(error)))
    page.goto("http://127.0.0.1:8000/")
    assert "5.00%" in page.locator("#bank output").inner_text()
    page.locator("#bank input[name=n]").fill("101")
    page.locator("#bank button").click()
    assert "bounded NPAs" in page.locator("#bank output").inner_text()
    page.locator("#growth input[name=current]").fill("125")
    page.locator("#growth button").click()
    assert "25.00%" in page.locator("#growth output").inner_text()
    page.locator("#dcf textarea").fill("100")
    page.locator("#dcf input[name=rate]").fill("10")
    page.locator("#dcf input[name=g]").fill("0")
    page.locator("#dcf button").click()
    assert "1,000" in page.locator("#dcf output").inner_text()
    page.locator("#vol textarea").fill("0.01,0.01")
    page.locator("#vol button").click()
    assert "0.00%" in page.locator("#vol output").inner_text()
    page.screenshot(path="dashboard.png",full_page=True)
    assert not errors,errors
    browser.close()

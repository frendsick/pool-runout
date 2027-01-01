"""Play the first shot after disconnecting from the static site."""

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread

from playwright.sync_api import expect, sync_playwright


def play_offline(page, url):
    page.goto(url)
    page.locator('[data-bw-hydrated="1"]').wait_for()
    page.context.set_offline(True)

    ball = page.locator(".ball")
    target = page.locator(".target")
    expect(ball).to_be_visible()
    expect(target).to_be_visible()
    finish_x = target.get_attribute("cx")
    finish_y = target.get_attribute("cy")
    start_y = float(ball.get_attribute("cy"))
    page.get_by_role("button", name="Play", exact=True).click()

    # The ball must travel toward the top cushion before reaching the target.
    page.wait_for_function(
        "y => document.querySelector('.ball').cy.baseVal.value < y", arg=start_y
    )
    expect(page.get_by_role("button", name="Replay")).to_be_visible()
    expect(ball).to_have_attribute("cx", finish_x)
    expect(ball).to_have_attribute("cy", finish_y)


if __name__ == "__main__":
    handler = partial(SimpleHTTPRequestHandler, directory="target/dist")
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server, sync_playwright() as pw:
        with pw.chromium.launch() as browser:
            page = browser.new_page()
            page.set_default_timeout(5000)
            Thread(target=server.serve_forever, daemon=True).start()
            try:
                play_offline(page, f"http://127.0.0.1:{server.server_port}/")
            finally:
                server.shutdown()

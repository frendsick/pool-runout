"""Set up and play shots after disconnecting from the static site."""

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread

from playwright.sync_api import expect, sync_playwright

TIMEOUT_MS = 5000


def load_offline(page, url):
    page.goto(url)
    page.locator('[data-bw-hydrated="1"]').wait_for()
    page.context.set_offline(True)


def play_diamond_check(page):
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
    expect(page.locator(".gauge")).to_have_text("1.65 m/s")
    expect(page.get_by_role("button", name="Replay")).to_be_visible()
    expect(ball).to_have_attribute("cx", finish_x)
    expect(ball).to_have_attribute("cy", finish_y)


def set_up_free_shot(page):
    mode = page.get_by_role("button", name="Free shot")
    mode.press("Enter")
    expect(mode).to_be_focused()
    ball = page.locator(".ball")
    start = ball.bounding_box()
    table = page.locator(".surface").bounding_box()
    page.mouse.move(start["x"] + start["width"] / 2, start["y"] + start["height"] / 2)
    page.mouse.down()
    page.mouse.move(table["x"] + table["width"] / 2, table["y"] + table["height"] / 2)
    page.mouse.up()
    expect(page.locator("#x")).to_have_value("127")
    expect(page.locator("#y")).to_have_value("63.5")
    page.locator("#aim").press("Home")
    speed = page.get_by_role("slider", name="Speed")
    speed.press("End")
    expect(speed).to_have_attribute("aria-valuetext", "4.50 m/s")
    speed.fill("350")
    speed.press("ArrowLeft")
    expect(speed).to_have_attribute("aria-valuetext", "3.49 m/s")
    speed.press("ArrowRight")
    expect(speed).to_have_attribute("aria-valuetext", "3.50 m/s")
    expect(page.locator(".reading strong", has_text="3.50 m/s")).to_be_visible()
    expect(page.locator(".gauge")).to_have_text("3.50 m/s")
    page.locator("#side").press("ArrowLeft")
    page.locator("#height").press("ArrowUp")
    stroke = page.locator(".gauge").inner_html()

    # With the ball at the centre, aim straight into the bottom side pocket.
    page.get_by_role("button", name="Play", exact=True).press("Space")
    expect(page.get_by_role("button", name="Replay")).to_be_visible()
    expect(ball).to_have_count(0)
    assert page.locator(".gauge").inner_html() == stroke
    page.get_by_role("button", name="Restore starting position").press("Enter")
    expect(ball).to_be_visible()
    assert float(ball.get_attribute("cx")) == 127
    assert float(ball.get_attribute("cy")) == 63.5


def play_contact_drill(page):
    page.get_by_role("button", name="Contact", exact=True).press("Enter")
    cue = page.locator(".ball")
    one = page.locator(".object-ball")
    expect(one).to_be_visible()
    expect(page.locator(".object-route")).not_to_have_css("stroke-dasharray", "none")
    start_y = one.bounding_box()["y"]
    page.get_by_role("button", name="Slow motion, quarter speed").click()
    page.get_by_role("button", name="Play", exact=True).click()

    # With stun the cue ball stops at contact while the 1 rolls into the pocket.
    page.wait_for_function(
        "y => document.querySelector('.object-ball')?.getBoundingClientRect().y < y",
        arg=start_y,
    )
    expect(page.get_by_role("button", name="Replay")).to_be_visible()
    expect(one).to_have_count(0)
    assert abs(float(cue.get_attribute("cy")) - 37.715) < 0.01
    page.get_by_role("button", name="Restore starting position").click()
    expect(one).to_be_visible()
    assert one.bounding_box()["y"] == start_y
    assert float(cue.get_attribute("cy")) == 57

    # The slider must stop at the last legal step before the cue ball.
    page.locator("#object-y").press("End")
    expect(page.locator("#object-y")).to_have_value("51.2")
    expect(page.locator("#object-y")).to_have_attribute("aria-valuetext", "51.2 cm")
    page.locator("#object-y").fill("34")

    # A thin cut with follow should preview a curve after contact.
    page.locator("#object-x").fill("131.3")
    page.locator("#height").press("End")
    # A curve is longer than the line between its endpoints.
    assert page.locator(".route:not(.object-route)").evaluate_all(
        """paths => paths.some(path => {
            const length = path.getTotalLength()
            const start = path.getPointAtLength(0)
            const end = path.getPointAtLength(length)
            return length > Math.hypot(end.x - start.x, end.y - start.y) + 0.01
        })"""
    )

    # Aiming across the cloth above the 1 must not select its number.
    ball = one.bounding_box()
    x = ball["x"] + ball["width"] / 2
    y = ball["y"] - 30
    page.mouse.move(x - 45, y)
    page.mouse.down()
    aim = page.locator("#aim")
    assert float(aim.input_value()) < 0
    page.mouse.move(x + 45, y)
    page.mouse.up()
    assert float(aim.input_value()) > 0
    assert page.evaluate("getSelection().toString()") == ""


def replay_by_touch(page):
    page.get_by_role("button", name="Contact", exact=True).tap()
    page.get_by_role("button", name="Three rails").tap()
    expect(page.locator(".number")).to_have_text("7")
    expect(page.locator("#object-x")).to_have_value("239.6")
    expect(page.locator(".surface")).to_be_in_viewport(ratio=1)

    # Reverse spin puts the 1 outside the previous range for Object X.
    page.get_by_role("button", name="Reverse spin").tap()
    expect(page.locator("#object-x")).to_have_value("73.7")
    expect(page.locator(".number")).to_have_text("1")
    page.get_by_role("button", name="Play", exact=True).tap()
    expect(page.get_by_role("button", name="Replay")).to_be_visible()
    expect(page.locator(".object-ball")).to_have_count(0)
    finish_y = page.locator(".target").get_attribute("cy")
    expect(page.locator(".ball")).to_have_attribute("cy", finish_y)

    page.get_by_role("button", name="Replay").tap()
    expect(page.get_by_role("button", name="Pause")).to_be_in_viewport()
    page.get_by_role("button", name="Power follow").tap()
    expect(page.locator(".number")).to_have_text("4")
    expect(page.get_by_role("button", name="Play", exact=True)).to_be_visible()


def play_pattern_by_touch(page):
    page.get_by_role("button", name="7–8–9").tap()
    balls = page.locator(".number")
    expect(balls).to_have_text(["7", "8", "9"])
    target = page.locator(".target")
    finish_x = target.get_attribute("cx")
    assert float(finish_x) < 127
    play = page.get_by_role("button", name="Play", exact=True)
    play.tap()
    # The cue ball rolls down to the bottom cushion before coming back to the 8.
    page.wait_for_function("() => document.querySelector('.ball').cy.baseVal.value > 120")
    expect(balls).to_have_text(["8", "9"])
    expect(page.locator(".ball")).to_have_attribute("cx", finish_x)

    page.get_by_role("button", name="Mirror the 9").tap()
    assert float(target.get_attribute("cx")) > 127
    # The outside spin on this cut is left of centre on both the gauge and the cue ball.
    assert "Side -" in page.locator(".surface").get_attribute("aria-label")
    tip = page.locator(".face").evaluate("face => parseFloat(face.style.getPropertyValue('--tip'))")
    assert tip < 50
    expect(page.locator(".surface")).to_be_in_viewport(ratio=1)

    for remaining in [["8", "9"], ["9"], []]:
        finish = [target.get_attribute(axis) for axis in ("cx", "cy")]
        expect(play).to_be_in_viewport(ratio=1)
        play.tap()
        # The next preview starts at the marked leave after both balls finish.
        expect(page.get_by_role("button", name="Pause")).to_be_hidden(timeout=10000)
        expect(balls).to_have_text(remaining)
        cue = page.locator(".ball")
        expect(cue).to_have_attribute("cx", finish[0])
        expect(cue).to_have_attribute("cy", finish[1])
    expect(page.get_by_role("status")).to_have_text("Table clear")


def aim_by_touch(page):
    page.get_by_role("button", name="Free shot").tap()
    table = page.locator(".surface").bounding_box()
    assert table["height"] > table["width"]
    ball = page.locator(".ball").bounding_box()
    # Portrait rotates the table clockwise. Screen right points to the top cushion.
    aim_offset_px = 60
    page.touchscreen.tap(ball["x"] + aim_offset_px, ball["y"] + ball["height"] / 2)
    assert abs(float(page.locator("#aim").input_value())) < 1
    page.get_by_role("button", name="Slow motion, quarter speed").tap()
    page.get_by_role("button", name="Play", exact=True).tap()
    min_travel_px = 5
    page.wait_for_function(
        "x => document.querySelector('.ball').getBoundingClientRect().x > x",
        arg=ball["x"] + min_travel_px,
    )
    page.get_by_role("button", name="Pause").tap()
    expect(page.get_by_role("button", name="Resume")).to_be_in_viewport()
    expect(page.locator(".gauge")).to_be_in_viewport(ratio=1)
    expect(page.locator(".surface")).to_be_in_viewport(ratio=1)
    # A short portrait viewport must still show the entire stroke during playback.
    page.set_viewport_size({"width": 320, "height": 480})
    expect(page.locator(".gauge")).to_be_in_viewport(ratio=1)
    expect(page.locator(".gauge span")).to_be_in_viewport(ratio=1)

    # In landscape, the mode switch and aiming hint share the header.
    page.set_viewport_size({"width": 480, "height": 320})
    page.get_by_role("button", name="Restore starting position").tap()
    expect(page.get_by_role("button", name="Play", exact=True)).to_be_in_viewport(ratio=1)


if __name__ == "__main__":
    handler = partial(SimpleHTTPRequestHandler, directory="target/dist")
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server, sync_playwright() as pw:
        with pw.chromium.launch() as browser:
            page = browser.new_page()
            page.set_default_timeout(TIMEOUT_MS)
            Thread(target=server.serve_forever, daemon=True).start()
            try:
                url = f"http://127.0.0.1:{server.server_port}/"
                load_offline(page, url)
                play_diamond_check(page)
                set_up_free_shot(page)
                play_contact_drill(page)
                phone = browser.new_page(
                    viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True
                )
                phone.set_default_timeout(TIMEOUT_MS)
                load_offline(phone, url)
                replay_by_touch(phone)
                play_pattern_by_touch(phone)
                aim_by_touch(phone)
            finally:
                server.shutdown()

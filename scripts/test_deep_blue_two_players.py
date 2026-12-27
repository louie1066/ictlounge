#!/usr/bin/env python3
"""Two player tests for Play Chess Against Deep Blue. Needs the built site and server running:
python3 generate.py, then  npx wrangler dev --port 8804  (or give another address as the first argument)."""
import sys
from playwright.sync_api import sync_playwright

URL = (sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8804") + "/games/play-against-deep-blue.html"


def status_has(page, text):
    page.wait_for_function("t => document.querySelector('[data-db-status]').textContent.includes(t)", arg=text)


def move(page, a, b):
    page.locator("[data-db-board] [data-square=%s]" % a).click()
    page.locator("[data-db-board] [data-square=%s]" % b).click()


def player(browser, errors, url=URL, width=390):
    page = browser.new_context(viewport={"width": width, "height": 800}).new_page()
    page.set_default_timeout(15000)
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(url)
    return page


def check(ok, name):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        raise SystemExit(1)


with sync_playwright() as p:
    browser = p.chromium.launch()
    errors = []

    # one device
    g = player(browser, errors)
    check(not g.is_visible(".db-menu-photo"), "story is closed at first")
    check(g.locator("[data-db-start]").bounding_box()["y"] < 800, "Start button is on the first phone screen")
    check(g.evaluate("document.documentElement.scrollWidth <= window.innerWidth"), "no sideways scroll on a phone")
    g.check("input[name=db-mode][value=two]")
    g.check("[data-db-auto]")
    g.click("[data-db-start]")
    status_has(g, "White to move")
    move(g, "f2", "f3")
    status_has(g, "Black to move")
    g.wait_for_timeout(1000)
    move(g, "e7", "e5")
    g.wait_for_timeout(1000)
    g.click("[data-db-undo]")
    status_has(g, "Black to move")
    g.wait_for_timeout(500)
    move(g, "e7", "e5")
    g.wait_for_timeout(1000)
    move(g, "g2", "g4")
    g.wait_for_timeout(1000)
    move(g, "d8", "h4")
    status_has(g, "Black wins")
    check(True, "two players on one device, with undo and turning board")

    # two devices
    a = player(browser, errors)
    a.check("input[name=db-mode][value=online]")
    a.click("[data-db-start]")
    status_has(a, "Waiting for the other player")
    code = a.inner_text("[data-db-codeout]")
    check(len(code) == 6 and code.isdigit(), "6 digit code shown")
    b = player(browser, errors, URL + "?join=" + code, 768)
    b.click("[data-db-join] button")
    status_has(a, "Your move")
    status_has(b, "opponent's move")
    check(b.inner_text("[data-db-bottomname]") == "You (Black)", "joiner is Black, at the bottom")
    move(a, "e2", "e4")
    status_has(b, "Your move")
    move(b, "e7", "e5")
    status_has(a, "Your move")
    check("1. e4 e5" in b.text_content("[data-db-caption]"), "moves reach both players")
    b.reload()
    status_has(b, "Your opponent's move")
    check("1. e4 e5" in b.text_content("[data-db-caption]"), "reload rejoins the same game")

    third = player(browser, errors)
    third.check("input[name=db-mode][value=online]")
    third.fill("[data-db-code]", code)
    third.click("[data-db-join] button")
    third.wait_for_function("document.querySelector('[data-db-menumsg]').textContent.includes('two players')")
    check(True, "a third player is turned away")

    a.click("[data-db-resign]")
    a.click("text=Yes, resign")
    status_has(b, "You win")
    a.click("button:has-text('Rematch')")
    status_has(b, "wants a rematch")
    b.click("button:has-text('Rematch')")
    status_has(b, "Your move")
    status_has(a, "opponent's move")
    check(True, "resign and rematch with colours swapped")
    b.click("[data-db-menubtn]")
    b.click("text=Yes, leave")
    status_has(a, "You win")
    check(b.is_visible("[data-db-menu]"), "leaving ends the game for both")
    check(not errors, "no page errors %s" % errors)
    browser.close()

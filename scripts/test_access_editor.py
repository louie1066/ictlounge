"""Access Basic: the datasheet of js/access-course.js with real key presses in Chrome (and WebKit and Firefox if Playwright has them), and with a phone's taps and
keyboard, where letters come as input events. No build needed. Run: python3 scripts/test_access_editor.py [folder for pictures]"""
import asyncio, functools, http.server, json, sys, threading
from pathlib import Path
from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parent.parent
BASE = {"file": "willow-lane", "tables": [{"name": "Animals", "fields": [["AnimalID", "auto"], ["AnimalName", "text"], ["Species", "text"], ["Age", "number"], ["Arrived", "date"], ["Adopted", "yesno"]],
        "rows": [[1, "Biscuit", "Dog", 4, "2026-03-05", False], [2, "Misty", "Cat", 2, "2026-03-09", True], [3, "Pepper", "Rabbit", 1, "2026-03-11", False], [4, "Rolo", "Dog", 7, "2026-03-20", False]]}],
        "queries": [{"name": "Dogs", "of": "Animals", "fields": ["AnimalName", "Age"], "where": {"Species": "Dog"}}], "save": {"folders": ["Documents", "Rescue"]}}
DESIGN = {"file": "willow-lane", "create": True, "design": True, "tables": [{"name": "Supplies", "key": "", "fields": [["ItemName", "text"], ["Weight", "text"], ["Kind", "text"]], "rows": [["Dog biscuits", "12", "Food"], ["Hay", "about 5", "Food"], ["Cat food", "2", "Food"]]}]}
GOOD = {"file": "willow-lane", "design": True, "rules": True, "import": [{"name": "new.csv", "text": "AnimalName,Species,Age\nPoppy,Goat,2\nJuno,Dog,45\n,Cat,1\nFern,Cat,x\n"}],
        "tables": [{"name": "Animals", "fields": [["AnimalID", "auto"], ["AnimalName", "text", {"required": True}], ["Species", "text", {"default": "Dog", "list": ["Dog", "Cat", "Goat"], "only": True}], ["Age", "number", {"rule": "Between 0 And 30", "message": "Type an age from 0 to 30."}]], "rows": [[1, "Biscuit", "Dog", 4], [2, "Misty", "Cat", 2]]}]}
FIND = {"file": "willow-lane", "design": True, "sort": True, "find": True, "filter": True, "tables": [{"name": "Animals", "fields": [["AnimalID", "auto"], ["AnimalName", "text"], ["Species", "text"], ["Age", "number"], ["Arrived", "date"], ["Adopted", "yesno"]],
        "rows": [[1, "Biscuit", "Dog", 4, "2026-03-05", False], [2, "Misty", "Cat", 2, None, True], [3, "Pepper", "Rabbit", 1, "2026-03-11", False], [4, "Rolo", "Dog", 7, "2025-12-20", False], [5, "Hazel", "Guinea pig", 10, "2026-01-02", True]]}]}
NEW = {"file": "Database1", "tables": [{"name": "Table1", "unsaved": True, "key": "Code", "fields": [["Code", "text"], ["Price", "money"]], "rows": [["A1", 2.5]]}]}
class Site(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        if self.path.startswith("/proto"):
            theme, base = ("dark" if "dark" in self.path else "light"), (NEW if "new" in self.path else DESIGN if "design" in self.path else GOOD if "good" in self.path else FIND if "find" in self.path else BASE)
            html = (f'<!doctype html><html data-theme="{theme}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="/css/styles.css"></head><body style="padding:12px;display:block">'
                    f'<div class="lesson"><div class="lesson-card"><div data-acc-base=\'{json.dumps(base)}\'></div></div></div><button id="after">After</button><script src="/js/access-course.js"></script></body></html>').encode()
            self.send_response(200); self.send_header("Content-Type", "text/html"); self.end_headers(); self.wfile.write(html)
        else: super().do_GET()
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Site, directory=str(ROOT)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{srv.server_port}/proto"
SHOTS = Path(sys.argv[1]) if len(sys.argv) > 1 else None
bad = n = 0
def ok(good, label, extra=""):
    global bad, n
    n += 1
    if not good: bad += 1; print("FAIL", label, extra)

async def main():
    async with async_playwright() as p:
        browsers = [("chrome", await p.chromium.launch(executable_path="/usr/bin/google-chrome"))]
        for name, kind in (("webkit", p.webkit), ("firefox", p.firefox)):
            try: browsers.append((name, await kind.launch()))
            except Exception: print("no", name, "here")
        for who, b in browsers:
            errs = []
            async def page(w=1024, path="", phone=False):
                c = await b.new_context(viewport={"width": w, "height": 800}, has_touch=phone, is_mobile=phone) if who != "firefox" or not phone else await b.new_context(viewport={"width": w, "height": 800})
                pg = await c.new_page(); pg.on("pageerror", lambda e: errs.append(str(e)))
                await pg.goto(URL + path); return pg
            pg = await page()
            cell = lambda r, f: f"tbody tr:nth-child({r}) [data-f='{f}']"
            val = lambda r, f: pg.input_value(cell(r, f))
            where = lambda: pg.evaluate("()=>{const a=document.activeElement;return a.dataset.f===undefined?a.id||a.className:[...a.closest('tbody').children].indexOf(a.closest('tr'))+1+','+a.dataset.f}")
            state = lambda: pg.inner_text(".acc-state")
            msg = lambda: pg.inner_text(".wd-status")
            K = pg.keyboard
            # typing and Tab
            await pg.click(cell(1, 1)); await K.press("Tab"); ok(await where() == "1,2", "Tab goes to the next field", await where())
            await K.type("Puppy"); ok(await val(1, 2) == "Puppy", "typing takes the place of the selected value", await val(1, 2)); ok("not saved" in await state(), "the pencil shows"); ok(await pg.locator("tbody tr:nth-child(1) .acc-pick svg").count() == 1, "pencil in the row")
            await K.press("Escape"); ok(await val(1, 2) == "Dog", "Esc undoes the field"); ok("All records" in await state(), "nothing left to save")
            await K.type("Puppy"); await K.press("Tab"); await K.type("5"); await K.press("Escape"); ok(await val(1, 3) == "4" and await val(1, 2) == "Puppy", "first Esc: only this field"); await K.press("Escape"); ok(await val(1, 2) == "Dog", "second Esc: the whole record")
            await K.press("Shift+Tab"); ok(await where() == "1,2", "Shift + Tab", await where())
            await pg.click(cell(1, 5)); ok(await pg.is_checked(cell(1, 5)), "a click ticks the box"); await K.press("Tab"); ok(await where() == "2,0", "Tab at the end goes to the next record", await where()); ok("saved" in await msg() and "All" in await state(), "and saves the record", await msg())
            await K.press("Shift+Tab"); ok(await where() == "1,5", "back over the edge", await where()); await K.press("Space"); ok(not await pg.is_checked(cell(1, 5)), "the space bar changes a tick box"); await K.press("Shift+Enter"); ok("All" in await state(), "Shift + Enter saves")
            # wrong type
            await pg.click(cell(2, 3)); await K.press("Control+a"); await K.type("two"); await K.press("Tab"); ok(await where() == "2,3" and "numbers" in await msg(), "a word in a number field is stopped", await msg())
            await pg.click(cell(4, 1)); await pg.wait_for_timeout(60); ok(await where() == "2,3", "a click elsewhere comes back", await where()); await K.press("Escape"); ok(await val(2, 3) == "2", "Esc brings the number back")
            await pg.click(cell(2, 4)); await K.press("Control+a"); await K.type("31/2/26"); await K.press("Enter"); ok("dates" in await msg(), "a wrong date is stopped"); await K.press("Control+a"); await K.type("7 April 2026"); await K.press("Enter"); ok(await val(2, 4) == "7-Apr-2026" and await where() == "2,5", "a date in words", await val(2, 4))
            # arrows, Home, End, F2
            await K.press("Shift+Tab"); await K.press("ArrowDown"); ok(await where() == "3,4", "Down arrow", await where()); await K.press("ArrowLeft"); ok(await where() == "3,3", "Left arrow", await where()); await K.press("Home"); ok(await where() == "3,0", "Home"); await K.press("End"); ok(await where() == "3,5", "End")
            await K.press("Control+Home"); ok(await where() == "1,0", "Ctrl + Home"); await K.type("9"); ok(await val(1, 0) == "1" and "fills in" in await msg(), "AutoNumber cannot be typed", await msg()); await K.press("Tab"); await K.press("F2"); await K.type("s"); ok(await val(1, 1) == "Biscuits", "F2: typing goes at the end", await val(1, 1)); await K.press("ArrowLeft"); ok(await where() == "1,1", "arrows stay in the text after F2"); await K.press("Escape")
            # record buttons
            await pg.click(".acc-rec-last"); ok(await pg.input_value(".acc-recbox") == "4", "last record"); await pg.click(".acc-rec-prev"); ok(await pg.input_value(".acc-recbox") == "3", "previous record"); await pg.fill(".acc-recbox", "2"); await K.press("Enter"); ok((await where()).startswith("2,"), "a number in the box", await where())
            # new record
            await K.press("Control++"); ok(await where() == "5,1", "Ctrl + + goes to the new row, first field to type in", await where()); await K.type("Poppy"); ok(await val(5, 0) == "5", "the AutoNumber comes by itself", await val(5, 0)); ok(await pg.locator("tbody tr").count() == 6, "a fresh empty row under it")
            await K.press("Tab"); await K.type("Goat"); await K.press("Tab"); await K.type("2"); await K.press("Tab"); await K.press("Tab"); ok("not saved" in await state(), "still not saved"); await K.press("Tab"); ok(await where() == "6,0" and "Record 5 is saved" in await msg(), "saved on leaving it", await msg())
            await K.press("Tab"); await K.type("X"); await K.press("Escape"); await K.press("Escape"); ok(await pg.locator("tbody tr").count() == 6, "Esc twice takes a new record away", await pg.locator("tbody tr").count())
            for _ in range(5): await K.press("Tab")
            ok("quiz-button" in await where() or "acc-rec" in await where(), "Tab leaves the table after the empty row", await where())
            # undo a saved change, delete
            await pg.click(cell(3, 1)); await K.press("Control+a"); await K.type("Salt"); await K.press("ArrowDown"); await K.press("Control+z"); ok(await val(3, 1) == "Pepper", "Ctrl + Z undoes the last saved change", await val(3, 1))
            await pg.click(cell(4, 1)); await K.press("Control+-"); ok(await pg.is_visible(".acc-card"), "Ctrl + - asks first"); await K.press("Escape"); ok(await val(4, 1) == "Rolo" and not await pg.is_visible(".acc-card"), "Esc is No")
            await pg.click("tbody tr:nth-child(4) .acc-pick"); await K.press("Delete"); await K.press("Enter"); ok(await val(4, 1) == "Poppy" and await pg.locator("tbody tr").count() == 5, "Yes deletes the record", await val(4, 1)); await K.press("Control+z"); ok("nothing to undo" in await msg(), "a deleted record does not come back", await msg())
            # other objects, tabs, pane, save as, leaving with F6
            await pg.dblclick(".acc-obj >> text=Dogs"); ok(await pg.locator(".acc-static tbody tr").count() == 1 and await pg.locator(".acc-tab").count() == 2, "a query opens in its own tab"); await pg.click(".acc-tab.is-on .acc-tabclose"); ok(await pg.locator(".acc-grid").count() == 1, "and closes")
            await pg.click(".acc-obj >> text=Dogs"); ok(await pg.locator(".acc-tab").count() == 1, "one click only selects"); await K.press("Enter"); ok(await pg.locator(".acc-tab").count() == 2, "Enter opens"); await pg.click(".acc-tabname >> text=Animals")
            await K.press("F11"); ok(await pg.locator(".is-shut").count() == 1, "F11 closes the pane"); await K.press("F11")
            await pg.click(cell(1, 1)); await K.press("F6"); ok("acc-rec" in await where(), "F6 leaves the table", await where())
            await pg.click(".acc-rb-saveas"); await K.type("a:b"); await K.press("Enter"); ok("cannot have" in await pg.inner_text(".wd-savebox-msg"), "a bad file name"); await pg.fill(".acc-card input", "rescue.accdb"); await pg.select_option(".acc-card select", "Rescue"); await pg.click(".acc-ok"); ok(await pg.inner_text(".wd-file") == "rescue.accdb", "Save Database As", await pg.inner_text(".wd-file"))
            if SHOTS and who == "chrome":
                await pg.click(cell(2, 1)); await pg.keyboard.type("x"); await pg.screenshot(path=SHOTS / "desk.png"); p2 = await page(path="?dark"); await p2.click(cell(2, 2)); await p2.click(".acc-rb-del"); await p2.screenshot(path=SHOTS / "dark.png")
            # a new table: name it, key rules
            pg = await page(path="?new"); K = pg.keyboard
            await pg.click(cell(2, 0)); await K.type("a1"); await K.press("Tab"); await K.type("$1,250"); await K.press("ArrowUp"); await pg.wait_for_timeout(50); ok("same Code" in await msg(), "a primary key twice is stopped", await msg()); await K.press("Control+a"); await K.type("A2"); await K.press("ArrowUp"); ok(await val(2, 1) == "$1,250.00", "money", await val(2, 1))
            await K.press("Control+s"); ok(await pg.is_visible(".acc-card"), "Ctrl + S asks for a table name"); await K.type("Prices"); await K.press("Enter"); ok(await pg.inner_text(".acc-tab.is-on .acc-tabname") == "Prices" and "Prices" in await pg.inner_text(".acc-sidelist"), "the table has its name")
            # Design View
            pg = await page(path="?design"); K = pg.keyboard; d = lambda r, c: f"tbody tr:nth-child({r}) [data-d='{c}']"; dv = lambda r, c: pg.input_value(d(r, c)); card = lambda: pg.inner_text(".acc-card"); shown = lambda: pg.locator(".acc-card:visible").count(); press = lambda c: pg.click(".acc-card " + c)
            await pg.click(".acc-rb-design"); ok(await pg.locator(".acc-design tbody tr").count() == 4 and await dv(1, "n") == "ItemName", "Design View has a row for each field and an empty one"); ok(await pg.locator(".acc-rb-key:visible").count() == 1 and await pg.locator(".acc-rb-add:visible").count() == 0, "the ribbon changes with the view")
            await pg.select_option(d(2, "t"), label="AutoNumber"); ok(await dv(2, "t") == "text" and "cannot change to AutoNumber" in await msg(), "a field with data cannot turn into AutoNumber", await msg())
            await pg.select_option(d(2, "t"), label="Number"); ok("not saved" in await state(), "the design is not saved yet"); await pg.click(".acc-rb-save"); ok("primary key" in await card(), "asks for a primary key"); await press(".acc-cancel"); ok("not saved" in await state(), "Cancel leaves the design as it was")
            await pg.click(".acc-rb-save"); await press(".acc-no"); ok("about 5" in await card() and "lost" in await card(), "warns before a value is lost", await card() if await shown() else ""); await press(".acc-no"); await pg.click(d(2, "n")); await pg.click(".acc-rb-undo"); ok(await dv(2, "t") == "text" and "Design saved" in await state(), "Undo takes the change back", await state())
            await pg.click(d(4, "n")); await K.type("SupplyID"); ok(await dv(4, "t") == "text" and await pg.locator(".acc-design tbody tr").count() == 5, "typing in the empty row makes a Short Text field, with a new empty row"); await pg.select_option(d(4, "t"), label="AutoNumber"); await pg.focus(d(4, "t")); await pg.click(".acc-rb-key"); ok(await pg.get_attribute(".acc-rb-key", "aria-pressed") == "true" and await pg.locator("tbody tr:nth-child(4) .acc-pick svg").count() == 1, "the key shows")
            await pg.click(d(1, "n")); await K.press("F6"); ok(await pg.evaluate("()=>document.activeElement.dataset.p") == "s", "F6 goes to the Field Properties"); await K.press("Control+a"); await K.type("900"); await K.press("Enter"); ok("1 to 255" in await msg(), "a Field Size that is too big"); await K.press("Control+a"); await K.type("30"); await K.press("F6"); ok(await pg.evaluate("()=>document.activeElement.dataset.d") == "n", "F6 goes back")
            await pg.click(d(2, "n")); await K.press("Control+a"); await K.type("Kind"); await K.press("Control+s"); ok("already a field" in await msg() and not await shown(), "two fields with one name are not saved", await msg()); await K.press("Control+a"); await K.type("Notes"); await K.press("Escape"); ok(await dv(2, "n") == "Kind", "Esc puts the name back", await dv(2, "n")); await pg.click(d(2, "n")); await K.press("Control+a"); await K.type("Weight")
            await pg.click(d(3, "n")); await pg.click(".acc-rb-remove"); ok("all the data" in await card(), "asks before a field with data is deleted"); await press(".acc-yes"); ok(await dv(3, "n") == "SupplyID", "the field is gone")
            await pg.click(".acc-rb-design"); ok("save the table" in await card(), "Datasheet View asks to save first"); await press(".acc-yes"); ok(await val(3, 2) == "3" and await val(1, 0) == "Dog biscuits" and await pg.locator("thead th").count() == 4, "the records follow the new design"); ok(await pg.get_attribute(cell(1, 0), "maxlength") == "30", "the Field Size limits typing")
            await pg.click(cell(4, 0)); await K.type("Something very long to buy"); await K.press("ArrowUp"); ok(await pg.evaluate("()=>[...document.querySelectorAll('.acc-cell')].every(c=>c.scrollWidth<=c.clientWidth+1)"), "columns get wider for a long value")
            await pg.click(".acc-rb-create"); await K.type("Day"); await pg.click(".acc-tab.is-on .acc-tabclose"); ok("save changes" in await card(), "closing a new table asks first"); await press(".acc-no"); ok(await pg.locator(".acc-obj").count() == 1, "No: the new table is gone")
            await pg.click(".acc-rb-create"); await K.type("Day"); await K.press("Tab"); await K.type("d"); await K.press("Tab"); await K.type("When we meet"); ok(await dv(1, "t") == "date" and await dv(1, "d") == "When we meet", "name, type and description with the keyboard only", await dv(1, "t")); await K.press("Control+s"); await K.type("Meetings"); await K.press("Enter"); await press(".acc-yes"); ok(await dv(1, "n") == "ID" and await dv(1, "t") == "auto" and "Design saved" in await state(), "Yes makes an ID field"); await pg.click(".acc-rb-design"); await pg.click(cell(1, 1)); ok("When we meet" in await pg.inner_text(".wd-statusbar"), "the description shows in the status bar")
            if SHOTS: await pg.click(".acc-rb-design"); await pg.screenshot(path=SHOTS / "design.png")
            # good data: rules, required fields, default values, lists
            pg = await page(path="?good"); K = pg.keyboard; alert = lambda: pg.inner_text(".acc-alert"); alerts = lambda: pg.locator(".acc-alert:visible").count(); items = lambda: pg.locator(".acc-list li").count()
            await pg.click(cell(1, 3)); await K.press("Control+a"); await K.type("300"); await K.press("Tab"); ok(await where() == "1,3" and "0 to 30" in await alert(), "the rule stops 300 and shows the text"); await K.press("Escape"); ok(await val(1, 3) == "4" and not await alerts(), "Esc: the old value, no message")
            await pg.click(cell(1, 3)); await K.press("Control+a"); await K.type("31"); await pg.click(cell(2, 1)); await pg.wait_for_timeout(60); ok(await where() == "1,3", "a click elsewhere comes back to the wrong value", await where()); await K.press("Control+a"); await K.type("30"); await K.press("Tab"); ok(await where() == "2,0" and not await alerts(), "30 is fine", await where())
            ok(await val(3, 2) == "Dog", "the default value shows in the new record row"); await pg.click(cell(3, 3)); await K.type("5"); await pg.click(cell(1, 1)); await pg.wait_for_timeout(60); ok(await where() == "3,1" and "AnimalName" in await alert(), "a required field that is empty", await where()); await K.type("Juno"); await K.press("ArrowUp"); ok("Record 3 is saved" in await msg() and await val(3, 2) == "Dog", "saved with a name and the default value", await msg())
            await pg.click(cell(4, 3)); await K.type("1"); await K.press("ArrowUp"); await pg.wait_for_timeout(60); await K.press("Escape"); await K.press("Escape"); ok(await pg.locator("tbody tr").count() == 4 and not await alerts(), "Esc twice leaves a new record with an empty required field", await pg.locator("tbody tr").count())
            await pg.click(cell(2, 2)); await K.press("Control+a"); await K.type("Hamster"); await K.press("Tab"); ok(await where() == "2,2" and "not in the list" in await alert(), "Limit to List"); await K.press("Control+a"); await K.type("goat"); await K.press("Tab"); ok(await val(2, 2) == "Goat", "the word as it is in the list", await val(2, 2))
            await pg.click(cell(1, 2)); await K.press("Alt+ArrowDown"); ok(await items() == 3, "Alt + Down opens the list"); await K.press("ArrowDown"); await K.press("Enter"); ok(await val(1, 2) == "Cat" and not await items() and "not saved" in await state(), "arrow and Enter choose", await val(1, 2)); await K.press("F4"); await K.press("Escape"); ok(not await items() and await val(1, 2) == "Cat", "Esc closes only the list"); await K.press("Escape"); ok(await val(1, 2) == "Dog", "the next Esc undoes the field", await val(1, 2))
            await pg.click("tbody tr:nth-child(2) .acc-drop"); await pg.click(".acc-list li >> nth=0"); ok(await val(2, 2) == "Dog", "the arrow and a click"); await pg.click("tbody tr:nth-child(1) .acc-drop"); await pg.click(cell(3, 1)); ok(not await items(), "a click elsewhere closes the list")
            # the settings in Design View
            prop = lambda x: f".acc-props [data-p='{x}']"
            await pg.click(".acc-rb-design"); await pg.click(d(4, "n")); await pg.fill(prop("vr"), "between 0 and 20"); await K.press("Tab"); ok(await pg.input_value(prop("vr")) == "Between 0 And 20", "the rule is written neatly", await pg.input_value(prop("vr"))); await pg.fill(prop("vr"), "=>0"); await K.press("Control+s"); ok("wrong way round" in await msg() and "not saved" in await state(), "a rule that Access cannot read is not saved", await msg())
            await pg.fill(prop("vr"), ">=0 and <=20"); await K.press("Control+s"); ok("test" in await card(), "Ctrl + S in the box takes the rule, and offers a test"); await press(".acc-yes"); ok("Biscuit: Age is 30" in await card(), "the test finds the old record", await card()); await press(".acc-ok"); ok("Design saved" in await state(), "and the design is saved")
            await pg.fill(prop("dv"), "many"); await K.press("Tab"); ok("does not fit" in await msg(), "a default value of the wrong type", await msg()); await pg.fill(prop("dv"), ""); await K.press("Tab"); await pg.click(d(2, "n")); await pg.select_option(d(2, "t"), label="Lookup Wizard..."); await press(".acc-next"); await press(".acc-next"); ok("at least one" in await card(), "an empty list"); await pg.fill(".acc-values", "A\nB\na\n"); await press(".acc-back"); await press(".acc-next"); await press(".acc-next"); await K.press("Enter"); ok(await pg.input_value(prop("li")) == '"A";"B"' and await dv(2, "t") == "text", "the wizard makes the list", await pg.input_value(prop("li"))); await pg.click(".acc-rb-undo"); ok(await pg.locator(prop("li")).count() == 0, "Undo takes the list away")
            if SHOTS and who == "chrome": await pg.click(d(4, "n")); await pg.screenshot(path=SHOTS / "good-design.png")
            # import
            pg = await page(path="?good"); K = pg.keyboard
            await pg.click(".acc-rb-import"); await pg.check(".acc-card input[type=radio] >> nth=1"); await press(".acc-next"); await press(".acc-next"); ok("First Row" in await pg.inner_text(".acc-card .wd-savebox-msg"), "append without the tick is stopped"); await pg.check(".acc-card input[type=checkbox]"); await press(".acc-next")
            ok("2 records" in await card() and "Row 3, Age: 45" in await card() and "Row 4, AnimalName" in await card() and "Row 5, Age" in await card(), "what happened to each row", await card()); await press(".acc-ok"); ok(await val(3, 1) == "Poppy" and await val(4, 0) == "4" and await val(4, 3) == "", "the records are there", [await val(4, 0), await val(4, 3)])
            await pg.click(".acc-rb-import"); await press(".acc-next"); await pg.check(".acc-card input[type=checkbox]"); await press(".acc-next"); await pg.fill(".acc-card input[type=text]", "Animals"); await press(".acc-next"); ok("already" in await card(), "a table name that is there"); await pg.fill(".acc-card input[type=text]", "Arrivals"); await press(".acc-next"); await press(".acc-ok"); ok(await pg.locator(".acc-obj").count() == 2 and await val(1, 0) == "1" and await val(2, 1) == "Juno", "a new table with a primary key")
            # sort, find and filter
            pg = await page(path="?find"); K = pg.keyboard; ids = lambda: pg.evaluate("()=>[...document.querySelectorAll('.acc-grid tbody tr:not(.is-new) [data-f=\\'0\\']')].map(x=>x.value).join('')"); rb = lambda x: pg.click(".acc-rb-" + x); head = lambda j: pg.click(f"th[data-h='{j}'] >> nth=0", position={"x": 12, "y": 12}); tick = lambda *w: tick_only(pg, w)
            async def tick_only(pg, words):
                await pg.uncheck(".acc-ticks input >> nth=0")
                for w in words: await pg.click(f".acc-ticks .acc-option >> text='{w}'")
                await press(".acc-ok")
            await pg.click(cell(2, 3)); await rb("asc"); ok(await ids() == "32145", "numbers sort as numbers: 1, 2, 4, 7, 10", await ids()); await rb("desc"); ok(await ids() == "54123", "descending", await ids()); ok(await pg.get_attribute("th[data-h='3']", "aria-sort") == "descending", "the heading says how it is sorted")
            await head(4); await rb("asc"); ok(await ids() == "24513", "an empty date comes first", await ids()); await rb("unsort"); ok(await ids() == "12345" and await pg.is_disabled(".acc-rb-unsort"), "Remove Sort", await ids())
            await head(3); await rb("asc"); await head(2); await rb("asc"); ok(await ids() == "21453", "Species, then Age", await ids())
            await pg.click(cell(1, 1)); await K.press("Control+a"); await K.type("Zed"); await head(1); await rb("asc"); ok("Zed" in await val(5, 1) and "saved" in await state(), "a sort saves the open record first", await val(5, 1)); await K.press("Control+z"); ok(await pg.locator("tbody tr").count() == 6, "Undo after a sort"); await rb("unsort"); ok(await val(2, 1) == "Misty", "the change is undone in the right record", await val(2, 1))
            await pg.click(cell(2, 3)); await K.type("x"); await rb("asc"); ok(await ids() == "12345" and "numbers" in await msg(), "a wrong value stops the sort", await msg()); await K.press("Escape")
            await K.press("Control++"); await K.type("Ada"); await head(1); await rb("asc"); ok(await ids() == "615234", "a new record goes to its place", await ids()); await rb("unsort"); await pg.click("tbody tr:nth-child(6) .acc-pick"); await K.press("Delete"); await K.press("Enter")
            await pg.click(cell(1, 2)); await rb("pick"); ok('Equals "Dog"' in await card() and "Contains" in await card(), "the menu of Selection", await card()); await pg.click('.acc-menuline >> nth=0'); ok(await ids() == "14" and await pg.inner_text(".acc-recof") == "of 2" and await pg.inner_text(".acc-rec-flt") == "Filtered", "filter by selection", await ids())
            await head(3); await rb("filter"); ok("10" not in await card(), "the list has only values that the other filter lets through", await card()); await tick("7"); ok(await ids() == "4", "two filters", await ids()); await pg.click(".acc-rec-flt"); ok(await ids() == "12345" and await pg.inner_text(".acc-rec-flt") == "Unfiltered", "the word under the table switches it off", await ids()); await rb("toggle"); ok(await ids() == "4", "and on again")
            await pg.click(".acc-colbtn >> nth=2"); await pg.click(".acc-menuline >> text=Clear filter from Species"); ok(await ids() == "4", "one filter cleared, the other stays"); await rb("unfilter"); ok(await ids() == "12345" and await pg.inner_text(".acc-rec-flt") == "No Filter", "Clear All Filters")
            await head(4); await rb("filter"); await tick("(Blanks)"); ok(await ids() == "2", "(Blanks)", await ids()); await rb("unfilter"); await rb("filter"); await pg.uncheck(".acc-ticks input >> nth=0"); await press(".acc-ok"); ok("at least one" in await card(), "nothing ticked"); await K.press("Escape"); ok(not await shown(), "Esc closes the list")
            await head(2); await rb("filter"); await tick("Dog"); await pg.click(cell(1, 2)); await K.press("Control+a"); await K.type("Cat"); await K.press("Shift+Enter"); ok(await ids() == "14", "a record that does not match any more stays until the filter runs again", await ids()); await rb("toggle"); await rb("toggle"); ok(await ids() == "4", "then it is hidden", await ids())
            await K.press("Control++"); await K.type("New"); await K.press("Shift+Enter"); await rb("unfilter"); ok(await ids() == "123457", "a record added in a filtered table", await ids()); await rb("design"); await rb("design"); ok(len(await ids()) == 6, "Design View and back")
            await head(2); await K.press("Control+f"); await K.type("pig"); await K.press("Enter"); ok("finished searching" in await pg.inner_text(".acc-find"), "Whole Field does not find a part", await pg.inner_text(".acc-find")); await pg.select_option(".acc-find select >> nth=1", label="Any Part of Field"); await K.press("Tab"); await pg.click(".acc-findnext"); ok(await pg.input_value("td.is-found input") == "Guinea pig" and await pg.input_value(".acc-recbox") == "5", "Any Part of Field does")
            await pg.select_option(".acc-find select >> nth=0", label="Current document (all fields)"); await pg.fill(".acc-find input", "ol"); await pg.click(".acc-findnext"); one = await pg.input_value("td.is-found input"); await pg.click(".acc-findnext"); ok(one == "Rolo" and "finished" in await pg.inner_text(".acc-find"), "all fields, then no more", one); await pg.fill(".acc-find input", "MISTY"); await K.press("Enter"); await K.press("Escape"); ok(await where() == "2,1" and not await pg.is_visible(".acc-find"), "Esc closes Find, and the cursor is in the value", await where())
            pg = await page(390, "?good", True); tap = pg.tap if who != "firefox" else pg.click; await tap("tbody tr:nth-child(1) .acc-drop"); ok(await items() == 3 and await pg.evaluate("()=>document.activeElement.inputMode") == "none", "phone: the list opens with no keyboard"); r = await pg.evaluate("()=>{const r=document.querySelector('.acc-list').getBoundingClientRect();return [r.left,r.right,innerWidth]}"); ok(r[0] >= 0 and r[1] <= r[2], "phone: the list is on the screen", r)
            if SHOTS and who == "chrome": await pg.screenshot(path=SHOTS / "good-phone.png")
            await tap(".acc-list li >> nth=1"); ok(await val(1, 2) == "Cat", "phone: a tap chooses", await val(1, 2))
            # a phone: taps, and a keyboard that sends words, not keys
            pg = await page(390, phone=True); K = pg.keyboard; tap = pg.tap if who != "firefox" else pg.click
            ok(await pg.locator(".is-small.is-shut").count() == 1, "phone: the pane is a closed bar")
            await tap(cell(1, 1)); ok(await where() == "1,1", "phone: a tap opens the cell"); await pg.evaluate("()=>{const c=document.activeElement;c.setSelectionRange(7,7)}")
            await K.insert_text(" Bun"); ok(await val(1, 1) == "Biscuit Bun", "phone: a whole word at once", await val(1, 1)); await K.press("Enter"); ok(await where() == "1,2", "phone: the Next key goes to the next field", await where())
            for f in (3, 4): await tap(cell(1, f)); ok(await pg.evaluate("()=>{const a=document.activeElement.getBoundingClientRect(),s=document.querySelector('.acc-scroll').getBoundingClientRect(),p=document.querySelector('th.is-pin').getBoundingClientRect();return a.left>=p.right-2&&a.right<=s.right+2}"), f"phone: field {f} is not under the first field")
            await tap(".acc-rb-undo"); ok(await val(1, 1) == "Biscuit", "phone: the Undo button is Esc", await val(1, 1))
            await tap(".acc-rb-add"); ok(await where() == "5,1", "phone: New goes to the new row", await where()); await K.insert_text("Poppy"); ok(await val(5, 0) == "5", "phone: new record starts"); await tap(cell(2, 1)); ok("Record 5 is saved" in await msg(), "phone: a tap on another record saves", await msg())
            ok(await pg.evaluate("()=>document.documentElement.scrollWidth<=innerWidth"), "phone: the page is not too wide"); ok(await pg.evaluate("()=>document.querySelector(\"[data-f='3']\").inputMode") == "decimal", "phone: number keyboard for numbers")
            if who == "chrome":   # composing, as Android keyboards do
                cdp = await pg.context.new_cdp_session(pg); await tap(cell(3, 1)); await pg.evaluate("()=>document.activeElement.select()")
                for w in ("S", "Sa", "San", "Sandy"): await cdp.send("Input.imeSetComposition", {"text": w, "selectionStart": len(w), "selectionEnd": len(w)})
                await cdp.send("Input.insertText", {"text": "Sandy"}); ok(await val(3, 1) == "Sandy", "phone: a word built letter by letter", await val(3, 1)); await tap(cell(4, 1)); ok("Record 3 is saved" in await msg(), "phone: and saved", await msg())
                await pg.set_viewport_size({"width": 390, "height": 420}); await tap(".acc-rb-add"); await pg.wait_for_timeout(200); r = await pg.evaluate("()=>{const r=document.activeElement.getBoundingClientRect();return [r.top,r.bottom,innerHeight]}"); ok(r[0] >= 0 and r[1] <= r[2], "phone: keyboard open, the new row is on the screen", r)
                if SHOTS: await pg.screenshot(path=SHOTS / "phone-keyboard.png"); await pg.set_viewport_size({"width": 390, "height": 800}); await pg.screenshot(path=SHOTS / "phone.png")
            ok(not errs, who + ": script errors", errs)
            print(who, "done")
        print(n - bad, "of", n, "passed")
asyncio.run(main())
raise SystemExit(1 if bad else 0)

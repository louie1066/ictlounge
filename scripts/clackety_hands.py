"""Uses Clackety as a learner does: real mouse and keyboard, in Chrome (Playwright). Used by test_clackety_course.py and make_clackety_shots.py.
An action is a list made by the methods of Steps in clackety_course_lib.py, such as ["drag", "mo_forward", "under", "go1", None, "f1"]."""
import pathlib
import tempfile

JS = r"""
window.CLK = {
  ws() { return Clackety.Editor.ws; },
  fly() { return this.ws().getFlyout().getWorkspace(); },
  to(ws, p) { const m = ws.getCanvas().getScreenCTM(); return [m.a * p.x + m.c * p.y + m.e, m.b * p.x + m.d * p.y + m.f]; },
  find(ref, ids) {
    if (ids[ref] && this.ws().getBlockById(ids[ref])) return this.ws().getBlockById(ids[ref]);
    if (ref.includes('@')) {
      const [type, home] = ref.split('@'), top = this.find(home, ids), list = home.endsWith('_start') ? top.getRootBlock().getDescendants(true) : [top.getInput('COND').connection.targetBlock()];
      return list.find(b => b.type === type);
    }
    const [kind, n] = ref.split('#');
    const [type, name] = kind.split(':');
    const list = this.ws().getAllBlocks(true).filter(b => b.type === type && !b.isInsertionMarker() && (!name || b.toString().includes(name)));
    const b = list[(n || 1) - 1];
    if (!b) throw new Error('no block ' + ref + ' in the workspace');
    return b;
  },
  grab(b) { return { x: b.outputConnection ? 12 : 9, y: b.previousConnection || b.outputConnection ? 15 : Math.max(15, b.getHeightWidth().height - 14 < 40 ? 24 : 24) }; },
  at(b) { const o = b.getRelativeToSurfaceXY(), g = this.grab(b); return this.to(b.workspace, { x: o.x + g.x, y: o.y + g.y }); },
  palette(kind) {
    const [type, name] = kind.split(':'), fw = this.fly();
    const b = fw.getTopBlocks(false).find(b => b.type === type && (!name || type === 'va_set' || type === 'va_add' || type === 'ct_count' || type.startsWith('ev_') || (type.startsWith('li_') && type !== 'li_get') || b.toString().toLowerCase().includes(name.toLowerCase())));
    if (!b) throw new Error(kind + ' is not in the palette now: ' + fw.getTopBlocks(false).map(b => b.type));
    const m = fw.getMetrics(), y = b.getRelativeToSurfaceXY().y * fw.scale;
    if (fw.scrollbar) fw.scrollbar.set(0, Math.max(0, y - 60 - (m.scrollTop || 0)));
    return b;
  },
  start(kind) { const b = this.palette(kind); return new Promise(done => setTimeout(() => done(this.at(b)), 60)); },
  show(b) { const p = this.at(b), r = document.getElementById('workspace').getBoundingClientRect(), left = r.left + (Clackety.Palette.open ? this.ws().getFlyout().getWidth() : 0);
    if (p[0] < left + 10 || p[0] > r.right - 160 || p[1] < r.top + 20 || p[1] > r.bottom - 130) { const ws = this.ws(); ws.scroll(ws.scrollX + left + 50 - p[0], ws.scrollY + r.top + r.height * 0.4 - p[1]); } },
  gap(b, slot) { const m = /^P(\d)$/.exec(slot); return m ? b.inputList.filter(i => i.name.startsWith('P_'))[m[1] - 1] : b.getInput(slot); },   // P1: the first parameter of the learner's own block
  room() {   // an empty place in the workspace, under everything
    const ws = this.ws(), r = document.getElementById('workspace').getBoundingClientRect(), left = r.left + (Clackety.Palette.open ? ws.getFlyout().getWidth() : 0);
    if (ws.getTopBlocks(false).length) { const box = ws.getBlocksBoundingBox(); ws.scroll(24 - box.left * ws.scale, r.height * 0.3 - box.bottom * ws.scale); }
    return [left + 80, r.top + r.height * 0.3 + (ws.getTopBlocks(false).length ? 110 : 0)];
  },
  beside() {   // an empty place on the right of all the blocks, near the top
    const ws = this.ws(), r = document.getElementById('workspace').getBoundingClientRect(), left = r.left + (Clackety.Palette.open ? ws.getFlyout().getWidth() : 0), box = ws.getBlocksBoundingBox();
    const over = Math.max(0, left - r.left + 24 + (box.right - box.left) * ws.scale + 200 - r.width);
    ws.scroll(24 - box.left * ws.scale - over, 24 - box.top * ws.scale);
    return [this.to(ws, { x: box.right, y: 0 })[0] + 50, r.top + 60];
  },
  both(a, b, where) {   // two blocks on the screen at once, for a drag from one to the other
    const ws = this.ws(), r = document.getElementById('workspace').getBoundingClientRect(), left = r.left + (Clackety.Palette.open ? ws.getFlyout().getWidth() : 0);
    const inside = p => p[0] > left + 8 && p[0] < r.right - 120 && p[1] > r.top + 14 && p[1] < r.bottom - 90;
    const p = this.at(a), low = () => where === 'under' && b.nextConnection ? this.to(ws, b.nextConnection) : this.at(b), n = low();
    if (inside(p) && inside(n)) return;
    ws.scroll(ws.scrollX + left + 60 - Math.min(p[0], n[0]), ws.scrollY + r.top + 40 - Math.min(p[1], n[1]));
    if (!inside(this.at(a)) || !inside(low())) throw new Error('the two blocks do not fit on the screen together: tell the learner to zoom out');
  },
  target(where, ref, slot, ids, moving, kind) {   // where the pointer must let go, so that the connections meet
    const b = this.find(ref, ids);
    if (moving) this.both(this.find(moving, ids), b, where); else this.show(b);
    const c = where === 'under' ? b.nextConnection : where === 'above' ? b.previousConnection : this.gap(b, slot || 'DO').connection;
    const mine = moving ? this.find(moving, ids) : this.palette(kind);
    const mc = c.type === 1 /* input */ ? mine.outputConnection : mine.previousConnection, o = mine.getRelativeToSurfaceXY(), g = this.grab(mine);
    const end = () => this.to(this.ws(), { x: c.x - (mc.x - o.x) + g.x + 4, y: c.y - (mc.y - o.y) + g.y + 4 });
    const over = end()[0] - (document.getElementById('workspace').getBoundingClientRect().right - 130), ws = this.ws();   // a wide block: move the workspace until its gap shows
    if (over > 0) ws.scroll(ws.scrollX - over, ws.scrollY);
    return end();
  },
  field(ref, key, ids) {
    const b = this.find(ref, ids); this.show(b);
    const own = b.getField(key), f = own || b.getInput(key).connection.targetBlock().inputList[0].fieldRow[0], area = document.getElementById('workspace').getBoundingClientRect();
    let r = f.getSvgRoot().getBoundingClientRect(); const ws = this.ws(), over = r.right - (area.right - 40);
    if (over > 0) { ws.scroll(ws.scrollX - over - 60, ws.scrollY); r = f.getSvgRoot().getBoundingClientRect(); }
    return [r.left + r.width / 2, r.top + r.height / 2];
  },
  top() { return this.ws().getAllBlocks(false).filter(b => !b.isShadow()).map(b => b.id); },
  button(text) { const bar = this.fly().scrollbar; if (bar) bar.set(0, 0); return new Promise(done => setTimeout(() => { const p = this.key(text), low = document.getElementById('workspace').getBoundingClientRect().bottom - 40; if (p[1] < low || !bar) return done(p); bar.set(0, p[1] - low + 40); setTimeout(() => done(this.key(text)), 80); }, 80)); },
  key(text) { const b = [...document.querySelectorAll('.blocklyFlyoutButton')].find(x => x.textContent.trim() === text); if (!b) throw new Error('no button ' + text); const r = b.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; },
  stage(x, y) { const r = document.getElementById('stage-canvas').getBoundingClientRect(); return [r.left + (x + 320) / 640 * r.width, r.top + (200 - y) / 400 * r.height]; }
};
"""


class Hands:
    def __init__(self, page, frame=None, element=None):
        """page: the Playwright page. frame, element: Clackety in an iframe, or None when the page is Clackety itself."""
        self.page, self.frame, self.element, self.ids = page, frame or page, element, {}
        self.saved = None
        self.then_button = False      # the next action presses a button of the palette, so it must not be closed first
        self.frame.evaluate(JS)

    def off(self):
        if not self.element:
            return 0, 0
        box = self.element.bounding_box()
        return box["x"], box["y"]

    def xy(self, p):
        dx, dy = self.off()
        return p[0] + dx, p[1] + dy

    def js(self, code, *args):
        return self.frame.evaluate(code, list(args))

    def pause(self, ms=60):
        self.page.wait_for_timeout(ms)

    def tap(self, thing):
        """Click where it is, as a learner does: Playwright's own click() may scroll the page first."""
        thing.wait_for()
        b, view = thing.bounding_box(), self.page.viewport_size
        x, y = b["x"] + b["width"] / 2, b["y"] + b["height"] / 2
        if 0 < x < view["width"] and 70 < y < view["height"] - 4:
            for _ in range(40):      # wait until nothing lies on top of it, such as a window that is just closing
                self.pause(50)
                if thing.evaluate("e => { const r = e.getBoundingClientRect(), at = e.ownerDocument.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2); return !!at && (e === at || e.contains(at)); }") and self.page.evaluate("([x, y, frame]) => { const at = document.elementFromPoint(x, y); return !frame || (at && at.tagName === 'IFRAME') || !!at; }", [x, y, bool(self.element)]):
                    break
            else:                    # in a long list, below the part that shows
                thing.evaluate("e => e.scrollIntoView({ block: 'center' })")
                self.pause(100)
            self.pause(60)
            b = thing.bounding_box()
            self.page.mouse.move(b["x"] + b["width"] / 2 - 3, b["y"] + b["height"] / 2 - 2)
            self.pause(40)
            self.page.mouse.click(b["x"] + b["width"] / 2, b["y"] + b["height"] / 2)
        else:
            thing.click()

    def click(self, p, **more):
        x, y = self.xy(p)
        self.page.mouse.move(x, y)
        self.page.mouse.click(x, y, **more)
        self.pause()

    def carry(self, start, end):
        (x, y), (u, v) = self.xy(start), self.xy(end)
        self.page.mouse.move(x, y)
        self.page.mouse.down()
        self.page.mouse.move(x + 8, y + 4, steps=2)
        self.page.mouse.move(u + 14, v + 14, steps=6)
        self.page.mouse.move(u, v, steps=4)
        self.pause(80)
        self.page.mouse.up()
        self.pause(120)

    def drag(self, kind, where, ref, slot, name):
        cat = self.js("([k]) => Clackety.Blocks.get(k).cat", kind.partition(":")[0])
        if self.js("() => Clackety.Palette.current") != cat or not self.js("() => Clackety.Palette.open"):
            self.tab(cat)
        before = set(self.js("() => CLK.top()"))
        end = self.js("() => CLK.room()") if where == "new" else self.js("() => CLK.beside()") if where == "beside" else self.js("([w, r, s, ids, k]) => CLK.target(w, r, s, ids, null, k)", where, ref, slot, self.ids, kind)
        self.carry(self.js("([k]) => CLK.start(k)", kind), end)
        new = [i for i in self.js("() => CLK.top()") if i not in before]
        assert len(new) == 1, f"dragging {kind} made {len(new)} blocks"
        self.ids[name] = new[0]
        self.joined(new[0], where, ref)

    def joined(self, ident, where, ref):
        loose = self.js("([i]) => !CLK.ws().getBlockById(i).getParent()", ident)
        if where in ("new", "beside"):
            assert loose, "the block joined something"
        elif where != "above":
            assert not loose, f"the block did not snap on: {where} {ref}"
            parent = self.js("([i]) => CLK.ws().getBlockById(i).getParent().id", ident)
            want = self.js("([r, ids]) => CLK.find(r, ids).id", ref, self.ids)
            assert parent == want, f"the block joined another block than {ref}"

    def tab(self, cat):
        self.tap(self.frame.locator(f'.cat-tab[data-cat="{cat}"]'))
        self.pause(120)

    def do(self, a):
        kind, *r = a
        f, page = self.frame, self.page
        if kind == "tile":
            self.tap(f.locator(f'#sprite-strip .sprite-tile[title^="{r[0]}"]'))
        elif kind == "press":
            self.tap(f.locator(f"#{r[0]}"))
        elif kind == "tab":
            if not self.then_button or self.js("() => Clackety.Palette.current") != r[0] or not self.js("() => Clackety.Palette.open"):   # it is open already
                self.tab(r[0])
        elif kind == "drag":
            self.drag(*r)
        elif kind == "move":
            if "@" in r[0]:
                self.ids["moved"], r[0] = self.js("([m, ids]) => CLK.find(m, ids).id", r[0], self.ids), "moved"
            for _ in range(4):       # a small screen: zoom out until both blocks are on it, as the course tells learners to do
                if r[1] == "new" or self.js("([r, m, ids, w]) => { try { CLK.both(CLK.find(m, ids), CLK.find(r, ids), w); return true; } catch (e) { return false; } }", r[2], r[0], self.ids, r[1]):
                    break
                self.tap(f.locator("#btn-zoom-out"))
                self.zoomed = getattr(self, "zoomed", 0) + 1
            end = self.js("() => CLK.room()") if r[1] == "new" else self.js("([w, t, s, ids, m]) => CLK.target(w, t, s, ids, m)", r[1], r[2], r[3] if len(r) > 3 else None, self.ids, r[0])
            self.carry(self.js("([m, ids]) => CLK.at(CLK.find(m, ids))", r[0], self.ids), end)
            self.joined(self.js("([m, ids]) => CLK.find(m, ids).id", r[0], self.ids), r[1], r[2] if len(r) > 2 else None)
        elif kind == "bin":
            box = self.js("() => { const r = document.querySelector('.blocklyTrash').getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }")
            self.js("([m, ids]) => CLK.show(CLK.find(m, ids))", r[0], self.ids)
            self.carry(self.js("([m, ids]) => CLK.at(CLK.find(m, ids))", r[0], self.ids), box)
            assert self.js("([i]) => !CLK.ws().getBlockById(i)", self.ids.get(r[0], "")), "the block is still there"
        elif kind == "delete":
            self.js("([m, ids]) => CLK.show(CLK.find(m, ids))", r[0], self.ids)
            self.click(self.js("([m, ids]) => CLK.at(CLK.find(m, ids))", r[0], self.ids))
            page.keyboard.press("Delete")
            self.pause(100)
            assert self.js("([i]) => !CLK.ws().getBlockById(i)", self.ids.get(r[0], "")), "the block is still there"
        elif kind == "fill":
            self.click(self.js("([b, k, ids]) => CLK.field(b, k, ids)", r[0], r[1], self.ids))
            box = f.locator(".blocklyHtmlInput")
            box.wait_for()
            page.keyboard.press("Control+a")
            page.keyboard.type(r[2])
            page.keyboard.press("Enter")
            self.pause()
        elif kind == "choose":
            self.click(self.js("([b, k, ids]) => CLK.field(b, k, ids)", r[0], r[1], self.ids))
            f.locator(".blocklyDropDownDiv .blocklyMenuItem, .blocklyMenu .blocklyMenuItem").filter(has_text=r[2]).filter(visible=True).first.wait_for()
            items = f.locator(".blocklyMenuItem").filter(visible=True)
            texts = [t.strip() for t in items.all_inner_texts()]
            self.tap(items.nth(texts.index(r[2])))
            self.pause(100)
        elif kind == "menu":
            before = set(self.js("() => CLK.top()"))
            self.js("([m, ids]) => CLK.show(CLK.find(m, ids))", r[0], self.ids)
            self.click(self.js("([m, ids]) => CLK.at(CLK.find(m, ids))", r[0], self.ids), button="right")
            self.tap(f.locator(".blocklyMenuItem").filter(has_text=r[1]).filter(visible=True).first)
            self.pause(150)
            new = [i for i in self.js("() => CLK.ws().getTopBlocks(false).map(b => b.id)") if i not in before]
            if len(r) > 2:
                assert len(new) == 1, f"{r[1]} made {len(new)} blocks"
                self.ids[r[2]] = new[0]
        elif kind == "copy":      # a block to another sprite, with the keyboard
            self.js("([m, ids]) => CLK.show(CLK.find(m, ids))", r[0], self.ids)
            self.click(self.js("([m, ids]) => CLK.at(CLK.find(m, ids))", r[0], self.ids))
            page.keyboard.press("Control+c")
        elif kind == "paste":
            before = set(self.js("() => CLK.top()"))
            self.click(self.js("() => { const r = document.getElementById('workspace').getBoundingClientRect(); for (let y = r.top + 60; y < r.bottom - 60; y += 20) for (let x = r.right - 60; x > r.right - 300; x -= 20) { const e = document.elementFromPoint(x, y); if (e && e.classList.contains('blocklyMainBackground')) return [x, y]; } throw new Error('no empty place'); }"))
            page.keyboard.press("Control+v")
            self.pause(300)
            new = [i for i in self.js("() => CLK.ws().getTopBlocks(false).map(b => b.id)") if i not in before]
            assert len(new) == 1, f"paste made {len(new)} blocks; {self.js('() => [String(document.activeElement.className.baseVal || document.activeElement.className), JSON.stringify(Blockly.clipboard.getLastCopiedData() || null).slice(0, 120)]')}"
            self.ids[r[0]] = new[0]
        elif kind == "button":
            self.click(self.js("([t]) => CLK.button(t)", r[0]))
            self.pause(150)
        elif kind == "text":   # a button, menu item or label with these words, in the window on top
            top = f.locator("dialog[open]").last if f.locator("dialog[open]").count() else f.locator("body")
            menu = f.locator(".cl-menu")
            scope = menu if menu.count() else top
            self.tap(scope.locator("button, label").filter(has_text=r[0]).filter(visible=True).first)
            self.pause(200)
        elif kind == "confirm":
            self.pause(200)
            if f.locator("dialog[open] .key-danger").count():
                self.tap(f.locator("dialog[open] .key-danger"))
                self.pause(200)
        elif kind == "input":
            f.locator(r[0]).fill(r[1])
        elif kind == "field":
            f.locator(f"#{r[0]}").fill(r[1])
            f.locator(f"#{r[0]}").press("Enter")
        elif kind == "select":
            f.locator(f"#{r[0]}").select_option(label=r[1])
        elif kind == "key":
            page.keyboard.press(r[0])
        elif kind == "hold":
            page.keyboard.down(r[0])
            self.pause(int(r[1] * 1000))
            page.keyboard.up(r[0])
        elif kind == "wait":
            self.pause(int(r[0] * 1000))
        elif kind == "hover":
            x, y = self.xy(self.js("([k]) => CLK.start(k)", r[0]))
            page.mouse.move(x + 8, y)
            page.mouse.move(x + 10, y + 2, steps=3)
            f.locator(".blocklyTooltipDiv").filter(visible=True).wait_for(timeout=4000)
        elif kind == "click-stage":
            self.click(self.js("([x, y]) => CLK.stage(x, y)", r[0], r[1]))
        elif kind == "point-stage":
            x, y = self.xy(self.js("([x, y]) => CLK.stage(x, y)", r[0], r[1]))
            page.mouse.move(x, y, steps=5)
        elif kind == "mouse":
            page.mouse.down() if r[0] == "down" else page.mouse.up()
        elif kind == "download":
            with page.expect_download() as got:
                self.tap(f.locator(".cl-menu button").filter(has_text=r[0]))
            self.saved = pathlib.Path(tempfile.mkdtemp()) / got.value.suggested_filename
            got.value.save_as(self.saved)
        elif kind == "upload":
            with page.expect_file_chooser() as got:
                self.tap(f.locator(".cl-menu button").filter(has_text=r[0]))
            got.value.set_files(str(self.saved))
            self.pause(500)
        elif kind == "answer":
            f.locator("#stage-ask input").fill(r[0])
            page.keyboard.press("Enter")
        else:
            raise ValueError("unknown action " + kind)
        self.pause(40)

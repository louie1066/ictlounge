/* Tests js/win-run.js, the practice PC of the Windows 11 course: every action (good and bad), every check type (pass and
   fail), save and load, the start options and the on-screen shortcuts. Expected: 0 problems. Run: node scripts/test_win_run.js */
const R = require("../js/win-run.js"), W = require("../js/win-run.js");
let bad = 0, count = 0;
const say = (...a) => { bad++; console.log("PROBLEM", ...a); };
const ok = (v, what) => { count++; if (!v) { say(what); } };
const covered = { good: new Set(), bad: new Set() };
const pcWith = (win) => { const pc = W.machine(win); if (pc.startBad.length) { say("start", JSON.stringify(win), JSON.stringify(pc.startBad)); } return pc; };
/* good: the action works (and, if given, "then" is true afterwards). no: it fails with a plain message and changes nothing. */
function good(pc, name, args, then) {
  const r = pc.act(name, args); covered.good.add(name);
  ok(r.ok, `${name} ${JSON.stringify(args)} failed: ${r.message}`);
  if (then) { ok(then(pc.s), `${name} ${JSON.stringify(args)}: wrong result`); }
  return pc;
}
function no(pc, name, args) {
  const state = () => JSON.stringify(Object.assign({}, pc.s, { tried: 0 })), before = state(), r = pc.act(name, args); covered.bad.add(name);
  ok(!r.ok && typeof r.message === "string" && r.message.length > 5 && !/[\u2013\u2014]/.test(r.message), `${name} ${JSON.stringify(args)} should fail with a message, got ${JSON.stringify(r)}`);
  ok(state() === before, `${name} ${JSON.stringify(args)} changed the state although it failed`);
  return pc;
}
const F = (s, p) => s.fs[p], front = (s) => s.wins[s.wins.length - 1];

/* power */
let pc = pcWith({ power: "off" });
no(pc, "unlock"); no(pc, "open", { app: "notepad" }); no(pc, "signin", { pin: "2580" }); no(pc, "restart"); no(pc, "shutdown"); no(pc, "sleep"); no(pc, "wake"); no(pc, "lock");
good(pc, "power_on", {}, (s) => s.power === "lock"); no(pc, "power_on");
good(pc, "unlock", {}, (s) => s.power === "signin"); no(pc, "signin", { pin: "1111" });
good(pc, "signin", { pin: "2580" }, (s) => s.power === "on");
good(pc, "lock", {}, (s) => s.power === "lock"); good(pc, "signin", { pin: "2580" });
good(pc, "sleep", {}, (s) => s.power === "sleep"); good(pc, "wake", {}, (s) => s.power === "lock"); good(pc, "signin", { pin: "2580" });
good(pc, "set", { key: "lock_away", value: "never" }); good(pc, "sleep"); good(pc, "wake", {}, (s) => s.power === "on");
pc = pcWith({ open: ["notepad"], state: { upd: { list: [{ name: "Big", state: "restart" }] } } });
good(pc, "restart", {}, (s) => s.power === "lock" && !s.wins.length && s.upd.list[0].state === "installed");
good(pc, "shutdown", {}, (s) => s.power === "off");

/* windows */
pc = pcWith();
no(pc, "close", { app: "notepad" }); no(pc, "open", { app: "paint" }); no(pc, "open", { app: "nothing" }); no(pc, "open", { app: "explorer", path: "Nowhere" });
good(pc, "open", { app: "notepad" }, (s) => front(s).app === "notepad" && s.run.some((r) => r.app === "notepad"));
good(pc, "open", { app: "notepad" }, (s) => s.wins.length === 2);
good(pc, "open", { app: "calc" }); good(pc, "open", { app: "calc" }, (s) => s.wins.length === 3);
good(pc, "open", { app: "settings", page: "system" }, (s) => front(s).data.page === "system");
good(pc, "front", { app: "calc" }, (s) => front(s).app === "calc"); no(pc, "front", { id: 999 });
good(pc, "min", { app: "calc" }, (s) => s.wins[0].app === "calc" && s.wins[0].state === "min"); no(pc, "min", { app: "calc" }); no(pc, "min", { app: "mail" });
good(pc, "restore", { app: "calc" }, (s) => front(s).app === "calc" && front(s).state === "normal"); no(pc, "restore", { app: "mail" });
good(pc, "max", { app: "calc" }, (s) => front(s).state === "max"); no(pc, "max", { app: "mail" });
good(pc, "restore", { app: "calc" }, (s) => front(s).state === "normal");
good(pc, "place", { app: "calc", x: 5, y: 6, w: 40, h: 50 }, (s) => front(s).x === 5 && front(s).w === 40); no(pc, "place", { app: "calc", x: "a" }); no(pc, "place", { app: "mail" });
good(pc, "snap", { app: "calc", to: "left" }, (s) => front(s).snap === "left" && front(s).w === 50); no(pc, "snap", { app: "calc", to: "up" });
good(pc, "show_desktop", {}, (s) => s.wins.every((w) => w.state === "min")); good(pc, "show_desktop", {}, (s) => s.wins.every((w) => w.state !== "min") && front(s).app === "calc");
good(pc, "close", { app: "calc" }, (s) => !s.wins.some((w) => w.app === "calc") && !s.run.some((r) => r.app === "calc"));
good(pc, "close", { id: front(pc.s).id });
good(pc, "set", { key: "snap", value: false }); no(pc, "snap", { app: "notepad", to: "left" });
pc = pcWith({ open: ["notepad"] });
good(pc, "desk_new", {}, (s) => s.desks.length === 2 && s.desk === 0);
good(pc, "desk_name", { n: 1, name: "Posters" }, (s) => s.desks[1] === "Posters"); no(pc, "desk_name", { n: 1, name: " " }); no(pc, "desk_name", { n: 9, name: "x" });
good(pc, "desk_move", { app: "notepad", n: 1 }, (s) => s.wins[0].desk === 1); no(pc, "desk_move", { app: "notepad", n: 1 }); no(pc, "desk_move", { app: "calc", n: 0 });
good(pc, "desk_go", { n: 1 }, (s) => s.desk === 1); no(pc, "desk_go", { n: 2 });
good(pc, "desk_close", { n: 1 }, (s) => s.desks.length === 1 && s.desk === 0 && s.wins[0].desk === 0); no(pc, "desk_close", { n: 0 });
for (let i = 0; i < 7; i++) { pc.act("desk_new"); } no(pc, "desk_new");
pc = pcWith({ open: ["calc", "notepad"] });
good(pc, "switch", { app: "calc" }, (s) => front(s).app === "calc"); no(pc, "switch", { app: "mail" });
no(pcWith(), "show_desktop_x");
good(pcWith(), "show_desktop");
pc = pcWith({ open: ["calc"], state: { run: [{ name: "Calculator", app: "calc", cpu: 90, mem: 900, stuck: true }] } });
no(pc, "close", { app: "calc" });

/* notepad and clipboard */
pc = pcWith();
no(pc, "note_type", { text: "a" }); no(pc, "note_save"); no(pc, "note_save_as", { path: "Documents/a" }); no(pc, "undo"); no(pc, "redo"); no(pc, "paste_text"); no(pc, "cut_text", { text: "a" }); no(pc, "voice_type", { text: "hi" });
good(pc, "note_open", { path: "Documents/rota.TXT" }, (s) => front(s).data.path === "Documents/Rota.txt" && /Monday/.test(front(s).data.text)); no(pc, "note_open", { path: "Pictures/Foyer.jpg" }); no(pc, "note_open", { path: "Documents/no.txt" });
pc = pcWith({ open: ["notepad"] });
no(pc, "undo"); no(pc, "redo"); no(pc, "note_save");
good(pc, "note_type", { text: "Hel" }); good(pc, "note_type", { text: "Hello" }, (s) => front(s).data.text === "Hello" && s.log.filter((l) => l[0] === "note_type").length === 1);
no(pc, "note_type", {});
good(pc, "undo", {}, (s) => front(s).data.text === "Hel"); good(pc, "redo", {}, (s) => front(s).data.text === "Hello");
no(pc, "note_save_as", { path: "Nowhere/a.txt" }); no(pc, "note_save_as", { path: "Documents/a?b" }); no(pc, "note_save_as", { path: "Documents/Rota.txt" });
good(pc, "note_save_as", { path: "Documents/Hello" }, (s) => F(s, "Documents/Hello.txt").t === "Hello");
good(pc, "note_type", { text: "Hello you" }); good(pc, "note_save", {}, (s) => F(s, "Documents/Hello.txt").t === "Hello you");
good(pc, "note_open", { path: "Documents/Rota.txt" }, (s) => s.wins.length === 2);
no(pc, "copy_text", { text: "" });
good(pc, "copy_text", { text: "A" }, (s) => s.clip.now.text === "A" && !s.clip.items.length); no(pc, "clip_use", { id: 1 }); no(pc, "clip_pin", { id: 1 });
good(pc, "paste_text", { at: 0 }, (s) => front(s).data.text.startsWith("ARota"));
good(pc, "cut_text", { text: "Rota " }, (s) => s.clip.now.text === "Rota " && !front(s).data.text.includes("Rota ")); no(pc, "cut_text", { text: "zzz" });
good(pc, "set", { key: "clip_history", value: true }); good(pc, "copy_text", { text: "one" }); good(pc, "copy_text", { text: "two" }, (s) => s.clip.items.length === 2);
const one = pc.s.clip.items[1].id;
good(pc, "clip_use", { id: one }, (s) => s.clip.now.text === "one" && front(s).data.text.endsWith("one")); no(pc, "clip_use", { id: 9999 });
good(pc, "clip_pin", { id: one }, (s) => s.clip.items[1].pin); no(pc, "clip_pin", { id: 9999 });
good(pc, "clip_clear", {}, (s) => s.clip.items.length === 1 && !s.clip.now); no(pc, "clip_clear");
good(pc, "voice_type", { text: " spoken" }, (s) => front(s).data.text.endsWith(" spoken")); no(pc, "voice_type", { text: "" });

/* files */
pc = pcWith();
good(pc, "mkdir", { path: "Documents/Films" }, (s) => F(s, "Documents/Films").d); no(pc, "mkdir", { path: "documents/films" }); no(pc, "mkdir", { path: "Documents/a:b" }); no(pc, "mkdir", { path: "Nowhere/x" }); no(pc, "mkdir", { path: "Documents/CON" });
good(pc, "new_file", { path: "Documents/Films/list" }, (s) => F(s, "Documents/Films/list.txt").t === ""); no(pc, "new_file", { path: "Documents/Films/list.txt" });
good(pc, "rename", { path: "Documents/Films/list.txt", to: "seen" }, (s) => F(s, "Documents/Films/seen.txt"));
no(pc, "rename", { path: "Documents/Films/seen.txt", to: "a/b" }); no(pc, "rename", { path: "Documents/Rota.txt", to: "Snack list.txt" }); no(pc, "rename", { path: "Documents", to: "Docs" }); no(pc, "rename", { path: "Documents/none", to: "x" });
good(pc, "rename", { path: "Documents/Rota.txt", to: "rota.txt" }, (s) => F(s, "Documents/rota.txt"));
good(pc, "rename", { path: "Documents/Letters", to: "Documents/Mail" }, (s) => F(s, "Documents/Mail/Thank you.txt"));
good(pc, "move", { paths: ["Documents/rota.txt", "Documents/Snack list.txt"], to: "Documents/Films" }, (s) => F(s, "Documents/Films/rota.txt") && !F(s, "Documents/rota.txt"));
no(pc, "move", { paths: "Documents/Films", to: "Documents/Films" }); no(pc, "move", { paths: "Documents/none", to: "Documents" }); no(pc, "move", { paths: "Downloads/trailer.mp4", to: "Nowhere" }); no(pc, "move", { paths: [], to: "Documents" });
good(pc, "copy", { paths: "Downloads/trailer.mp4", to: "Downloads" }, (s) => F(s, "Downloads/trailer - Copy.mp4"));
good(pc, "copy", { paths: "Downloads/trailer.mp4", to: "Downloads" }, (s) => F(s, "Downloads/trailer - Copy (2).mp4"));
good(pc, "copy", { paths: "Downloads/trailer.mp4", to: "Videos" }); no(pc, "copy", { paths: "Downloads/trailer.mp4", to: "Videos" });
no(pc, "file_paste", { to: "Music" }); no(pc, "file_copy", { paths: "Music/none" }); no(pc, "file_cut", { paths: "Music" });
good(pc, "file_copy", { paths: "Music/Interval.mp3" }); good(pc, "file_paste", { to: "Videos" }, (s) => F(s, "Videos/Interval.mp3") && F(s, "Music/Interval.mp3"));
good(pc, "file_cut", { paths: "Videos/Interval.mp3" }); good(pc, "file_paste", { to: "Pictures" }, (s) => F(s, "Pictures/Interval.mp3") && !F(s, "Videos/Interval.mp3") && !s.clip.now);
good(pc, "file_undo", {}, (s) => F(s, "Videos/Interval.mp3") && !F(s, "Pictures/Interval.mp3"));
good(pc, "delete", { paths: "Documents/Films" }, (s) => !F(s, "Documents/Films/rota.txt") && s.bin.length === 1 && Object.keys(s.bin[0].kids).length === 3);
good(pc, "file_undo", {}, (s) => F(s, "Documents/Films/rota.txt") && !s.bin.length);
no(pc, "delete", { paths: "Documents" }); no(pc, "delete", { paths: ["Videos/Interval.mp3", "nope"] });
good(pc, "delete", { paths: "Documents/Films" });
good(pc, "bin_restore", { path: "documents/films" }, (s) => F(s, "Documents/Films/seen.txt")); no(pc, "bin_restore", { path: "Documents/Films" });
good(pc, "delete", { paths: "Videos/Interval.mp3" }); good(pc, "delete_forever", { paths: "Videos/Interval.mp3" }, (s) => !s.bin.length);
good(pc, "delete_forever", { paths: "Music/Interval.mp3" }, (s) => !F(s, "Music/Interval.mp3") && !s.bin.length); no(pc, "delete_forever", { paths: "Music/Interval.mp3" });
no(pc, "bin_empty"); good(pc, "delete", { paths: "Downloads/trailer.mp4" }); good(pc, "bin_empty", {}, (s) => !s.bin.length);
pc = pcWith(); no(pc, "file_undo");
good(pc, "zip", { paths: ["Documents/Rota.txt", "Documents/Letters"], to: "Documents/Pack" }, (s) => F(s, "Documents/Pack.zip").zip["Letters/Thank you.txt"]);
no(pc, "zip", { paths: "Documents/Rota.txt", to: "Documents/Pack.zip" }); no(pc, "zip", { paths: "nope", to: "Documents/x" });
good(pc, "unzip", { path: "Documents/Pack.zip" }, (s) => F(s, "Documents/Pack/Letters/Thank you.txt"));
good(pc, "unzip", { path: "Downloads/tickets.zip", to: "Desktop/Tickets" }, (s) => F(s, "Desktop/Tickets/adult.txt").t); no(pc, "unzip", { path: "Downloads/tickets.zip", to: "Desktop/Tickets" }); no(pc, "unzip", { path: "Documents/Rota.txt" });
good(pc, "go", { path: "Documents" }, (s) => front(s).data.tabs[0] === "Documents"); no(pc, "go", { path: "Nowhere" });
good(pc, "view", { mode: "large" }, (s) => front(s).data.view === "large"); no(pc, "view", { mode: "huge" });
good(pc, "sort", { by: "date", desc: true }, (s) => front(s).data.desc); no(pc, "sort", { by: "colour" });
good(pc, "group", { by: "type" }, (s) => front(s).data.group === "type"); no(pc, "group", { by: "x" });
good(pc, "tab_new", { path: "Music" }, (s) => front(s).data.tabs.length === 2 && front(s).data.tab === 1); no(pc, "tab_new", { path: "Nowhere" });
good(pc, "tab_go", { n: 0 }, (s) => front(s).data.tab === 0); no(pc, "tab_go", { n: 5 });
good(pc, "tab_close", { n: 1 }, (s) => front(s).data.tabs.length === 1); no(pc, "tab_close", { n: 4 });
good(pc, "search", { text: "rota", where: "files" }, (s) => front(s).data.search === "rota"); good(pc, "search", { text: "calc", where: "start" }); good(pc, "search", { text: "dark", where: "settings" }, (s) => front(s).app === "settings");
no(pc, "search", { text: "", where: "files" }); no(pc, "search", { text: "a", where: "web" });
pc = pcWith();
no(pc, "usb_eject"); no(pc, "usb_pull");
good(pc, "usb_in", {}, (s) => s.dev.usb && F(s, "USB").d); no(pc, "usb_in");
good(pc, "copy", { paths: "Documents/Rota.txt", to: "USB" });
good(pc, "usb_eject", {}, (s) => !s.dev.usb && !F(s, "USB/Rota.txt")); good(pc, "usb_in", {}, (s) => F(s, "USB/Rota.txt"));
good(pc, "delete", { paths: "USB/Rota.txt" }, (s) => !s.bin.length);
good(pc, "note_open", { path: "Documents/Rota.txt" }); good(pc, "note_save_as", { path: "USB/r" }); good(pc, "note_type", { text: "new" }); no(pc, "usb_eject");
good(pc, "usb_pull", {}, (s) => !s.dev.usb && front(s).data.path === null);
good(pc, "keep", { path: "OneDrive/Prices.txt", how: "always" }, (s) => F(s, "OneDrive/Prices.txt").od === "always");
good(pc, "keep", { path: "OneDrive/Prices.txt", how: "online" }); no(pc, "keep", { path: "Documents/Rota.txt", how: "always" }); no(pc, "keep", { path: "OneDrive/Prices.txt", how: "x" });
good(pc, "wifi_leave"); no(pc, "note_open", { path: "OneDrive/Prices.txt" });

/* settings and apps */
pc = pcWith();
good(pc, "set", { key: "theme", value: "dark" }, (s) => s.set.theme === "dark"); good(pc, "set", { key: "scale", value: "125" }, (s) => s.set.scale === 125);
good(pc, "set", { key: "airplane", value: true }, (s) => !s.set.wifi && !s.set.bluetooth && !s.net.online);
good(pc, "set", { key: "airplane", value: false }, (s) => s.net.online);
good(pc, "set", { key: "wifi", value: false }, (s) => !s.net.online); good(pc, "set", { key: "wifi", value: true }, (s) => s.net.online);
good(pc, "set", { key: "notify_mail", value: false }); good(pc, "set", { key: "default_txt", value: "browser" });
no(pc, "set", { key: "nothing", value: 1 }); no(pc, "set", { key: "volume", value: 101 }); no(pc, "set", { key: "theme", value: "pink" }); no(pc, "set", { key: "dnd", value: "yes" }); no(pc, "set", { key: "display_mode", value: "extend" });
good(pc, "install", { app: "paint", from: "store" }, (s) => s.apps.paint.on); no(pc, "install", { app: "paint" }); no(pc, "install", { app: "free-codec-pack", from: "store" }); no(pc, "install", { app: "free-codec-pack", from: "web" }); no(pc, "install", { app: "zzz" });
good(pc, "pin", { app: "paint", to: "taskbar" }, (s) => s.taskbar.includes("paint")); no(pc, "pin", { app: "paint", to: "taskbar" }); no(pc, "pin", { app: "paint", to: "wall" }); no(pc, "pin", { app: "film-quiz", to: "start" });
good(pc, "unpin", { app: "paint", from: "taskbar" }, (s) => !s.taskbar.includes("paint")); no(pc, "unpin", { app: "paint", from: "taskbar" });
good(pc, "startup", { app: "mail", on: false }, (s) => !s.apps.mail.startup); no(pc, "startup", { app: "film-quiz", on: true });
good(pc, "default_app", { ext: ".jpg", app: "paint" }, (s) => s.set.default_jpg === "paint"); no(pc, "default_app", { ext: ".jpg", app: "film-quiz" }); no(pc, "default_app", { ext: "", app: "paint" });
good(pc, "uninstall", { app: "paint" }, (s) => !s.apps.paint.on); no(pc, "uninstall", { app: "paint" }); no(pc, "uninstall", { app: "settings" });
good(pc, "update_app", { app: "photos" }, (s) => !s.apps.photos.update); no(pc, "update_app", { app: "photos" }); good(pc, "update_app", { app: "all" }, (s) => !s.apps.notepad.update); no(pc, "update_app", { app: "all" });
good(pc, "set", { key: "smartscreen", value: false }); good(pc, "install", { app: "free-codec-pack", from: "web" }, (s) => s.sec.threats.length === 1);
good(pc, "scan", { kind: "quick" }, (s) => s.sec.scans[0] === "quick"); no(pc, "scan", { kind: "slow" });
good(pc, "threat_remove", { name: pc.s.sec.threats[0].name }, (s) => !s.sec.threats.length && s.sec.quarantined.length === 1 && !s.apps["free-codec-pack"].on); no(pc, "threat_remove", { name: "x" });
good(pc, "scan", { kind: "offline" }, (s) => s.power === "lock");
pc = pcWith({ set: { wifi: false } }); no(pc, "install", { app: "paint" }); no(pc, "update_app", { app: "all" }); no(pc, "update_check"); no(pc, "update_install");

/* devices */
pc = pcWith();
good(pc, "printer_add", { name: "office printer" }, (s) => s.dev.printers.length === 2); no(pc, "printer_add", { name: "Office printer" }); no(pc, "printer_add", { name: "Moon printer" });
good(pc, "printer_default", { name: "Office printer" }, (s) => s.dev.printers[1].def && !s.dev.printers[0].def); no(pc, "printer_default", { name: "x" });
good(pc, "print", { file: "Documents/Rota.txt", copies: 2, orient: "landscape" }, (s) => s.prints[0].printer === "Office printer" && s.prints[0].copies === 2);
no(pc, "print", { file: "Documents/none.txt" }); no(pc, "print", { file: "Documents/Rota.txt", copies: 0 }); no(pc, "print", { file: "Documents/Rota.txt", printer: "x" }); no(pc, "print", {});
const job = pc.s.dev.queue[0].id;
no(pc, "queue_resume", { id: job }); good(pc, "queue_pause", { id: job }, (s) => s.dev.queue[0].state === "paused"); no(pc, "queue_pause", { id: job });
good(pc, "queue_resume", { id: job }, (s) => s.dev.queue[0].state === "printing"); good(pc, "queue_cancel", { id: job }, (s) => !s.dev.queue.length); no(pc, "queue_cancel", { id: job }); no(pc, "queue_pause", { id: job });
good(pc, "bt_pair", { name: "Foyer speaker" }, (s) => s.dev.bt.length === 1); no(pc, "bt_pair", { name: "Foyer speaker" }); no(pc, "bt_pair", { name: "x" });
good(pc, "bt_remove", { name: "Foyer speaker" }, (s) => !s.dev.bt.length); no(pc, "bt_remove", { name: "Foyer speaker" });
good(pc, "set", { key: "bluetooth", value: false }); no(pc, "bt_pair", { name: "Foyer speaker" });
good(pc, "wifi_leave", {}, (s) => !s.net.wifi && !s.net.online); no(pc, "wifi_leave");
no(pc, "wifi_join", { name: "Moonlight-Staff", pass: "wrong" }); no(pc, "wifi_join", { name: "x" });
good(pc, "wifi_join", { name: "Moonlight-Staff", pass: "popcorn2026" }, (s) => s.net.online);
good(pc, "wifi_join", { name: "Moonlight-Guest" }, (s) => s.net.wifi === "Moonlight-Guest");

/* screenshots, notices, accounts, updates */
pc = pcWith();
no(pc, "snip_mark"); no(pc, "snip_save", { path: "Pictures/a" }); no(pc, "snip", { mode: "star" });
good(pc, "snip", { mode: "rect" }, (s) => s.shots.mode === "rect" && s.clip.now.image); good(pc, "snip_mark", {}, (s) => s.shots.marked);
good(pc, "snip_save", { path: "Pictures/Cut" }, (s) => s.shots.saved === "Pictures/Cut.png" && F(s, "Pictures/Cut.png")); no(pc, "snip_save", { path: "Pictures/Cut.png" });
good(pc, "print_screen", {}, (s) => s.shots.mode === "full");
no(pcWith({ power: "lock" }), "print_screen");
good(pc, "note_clear", { id: 1 }, (s) => s.notes.length === 1); no(pc, "note_clear", { id: 1 }); good(pc, "note_clear", { id: "all" }, (s) => !s.notes.length); no(pc, "note_clear", { id: "all" });
no(pc, "focus_stop"); good(pc, "focus_start", { min: 30 }, (s) => s.set.dnd && s.focus.min === 30); no(pc, "focus_start", { min: 30 }); good(pc, "focus_stop", {}, (s) => !s.set.dnd && !s.focus); no(pc, "focus_start", { min: 1 });
good(pc, "pin_set", { pin: "8642" }, (s) => s.pin === "8642"); no(pc, "pin_set", { pin: "12" }); no(pc, "pin_set", { pin: "abcd" });
good(pc, "account_add", { name: "Sam", kind: "standard" }, (s) => s.accounts.length === 3); no(pc, "account_add", { name: "sam" }); no(pc, "account_add", { name: "" }); no(pc, "account_add", { name: "B", kind: "boss" });
good(pc, "account_kind", { name: "Sam", kind: "administrator" }, (s) => s.accounts[2].kind === "administrator"); no(pc, "account_kind", { name: "Zed", kind: "standard" });
good(pc, "account_remove", { name: "Sam" }, (s) => s.accounts.length === 2); no(pc, "account_remove", { name: "Riley" }); no(pc, "account_remove", { name: "Sam" });
no(pc, "update_resume"); no(pc, "update_pause", { weeks: 9 });
good(pc, "update_check", {}, (s) => s.upd.checked); good(pc, "update_pause", { weeks: 2 }, (s) => s.upd.paused === 2); no(pc, "update_check"); no(pc, "update_install");
good(pc, "update_resume", {}, (s) => !s.upd.paused); good(pc, "update_install", {}, (s) => s.upd.list[0].state === "restart" && s.upd.list[1].state === "installed"); no(pc, "update_install");

/* mail and fixing */
pc = pcWith();
good(pc, "mail_open", { id: "m1" }); no(pc, "mail_open", { id: "zz" }); no(pc, "mail_link", { id: "m1" });
good(pc, "mail_link", { id: "m4" }, (s) => front(s).app === "browser" && front(s).data.blocked);
good(pc, "mail_report", { id: "m4" }, (s) => s.mail[3].state === "reported"); no(pc, "mail_report", { id: "m4" });
good(pc, "mail_delete", { id: "m2" }, (s) => s.mail[1].state === "deleted"); no(pc, "mail_delete", { id: "m2" });
pc = pcWith({ open: ["calc"], state: { run: [{ name: "System", app: null, cpu: 1, mem: 9, stuck: false }, { name: "Calculator", app: "calc", cpu: 99, mem: 900, stuck: true }] } });
{ const q = R.machine(); good(q, "perm", { what: "camera", app: "browser", on: false }, (s) => s.perm.camera.apps.browser === false); good(q, "perm", { what: "camera", on: false }, (s) => !s.perm.camera.on); no(q, "perm", { what: "camera", app: "browser", on: true }); no(q, "perm", { what: "fish", on: true }); }
good(pc, "end_task", { name: "Calculator" }, (s) => !s.wins.length && s.run.length === 1); no(pc, "end_task", { name: "Calculator" }); no(pc, "end_task", { name: "System" });
pc = pcWith();
good(pc, "cleanup", { items: ["temp", "downloads"] }, (s) => s.store.free === 19 && s.store.temp.temp === 0 && !F(s, "Downloads/film-times.txt")); no(pc, "cleanup", { items: ["temp"] }); no(pc, "cleanup", { items: [] }); no(pc, "cleanup", { items: ["x"] });
pc = pcWith({ state: { net: { router: "stuck" } } });
ok(!pc.s.net.online, "stuck router is offline");
good(pc, "troubleshoot", { what: "network" }, (s) => s.notes.length === 3); good(pc, "router_restart", {}, (s) => s.net.online);
good(pc, "troubleshoot", { what: "audio" }); good(pc, "troubleshoot", { what: "printer" }); good(pc, "troubleshoot", { what: "bluetooth" }); good(pc, "troubleshoot", { what: "windows_update" }); no(pc, "troubleshoot", { what: "toaster" });
no(pcWith({ power: "off" }), "router_restart");
pc = pcWith();
no(pc, "restore_file", { path: "Documents/Rota.txt", from: "onedrive" }); no(pc, "backup_run", { folders: [] }); no(pc, "backup_run", { folders: ["Nope"] }); no(pc, "backup_drive");
good(pc, "backup_run", { folders: ["documents"] }, (s) => s.backup.done && s.backup.folders[0] === "Documents");
good(pc, "delete_forever", { paths: "Documents/Rota.txt" });
good(pc, "restore_file", { path: "Documents/Rota.txt", from: "onedrive" }, (s) => F(s, "Documents/Rota.txt").t); no(pc, "restore_file", { path: "Music/Interval.mp3", from: "onedrive" });
good(pc, "usb_in"); good(pc, "backup_drive", {}, (s) => s.backup.drive);
no(pc, "point_make", { name: "" }); good(pc, "point_make", { name: "Before" }, (s) => s.points.length === 1); good(pc, "install", { app: "paint" });
good(pc, "point_use", { name: "Before" }, (s) => !s.apps.paint.on && s.power === "lock" && F(s, "Documents/Rota.txt")); good(pc, "signin", { pin: "2580" }); no(pc, "point_use", { name: "x" });
no(pc, "reset_pc", {}); good(pc, "reset_pc", { keep: true }, (s) => s.reset.keep && F(s, "Documents/Rota.txt"));
good(pc, "signin", { pin: "2580" }); good(pc, "reset_pc", { keep: false }, (s) => !F(s, "Documents/Rota.txt") && F(s, "Documents").d);

/* help */
pc = pcWith();
good(pc, "magnify", { to: 300 }, (s) => s.set.magnifier && s.set.zoom === 300); good(pc, "magnify", { to: "off" }, (s) => !s.set.magnifier); no(pc, "magnify", { to: 900 });
good(pc, "narrate", { on: true }, (s) => s.set.narrator); no(pcWith({ power: "sleep" }), "narrate", { on: true });

/* shortcuts */
pc = pcWith();
good(pc, "key", { combo: "Win+E" }, (s) => front(s).app === "explorer" && s.log.some((l) => l[0] === "open") && s.log.some((l) => l[0] === "key" && l[1].combo === "win+e"));
good(pc, "key", { combo: "win+i" }, (s) => front(s).app === "settings");
good(pc, "key", { combo: "win+left" }, (s) => front(s).snap === "left"); good(pc, "key", { combo: "win+up" }, (s) => front(s).snap === "tl");
good(pc, "key", { combo: "win+down" }, (s) => front(s).snap === "left"); good(pc, "key", { combo: "win+right" }, (s) => front(s).snap === null);
good(pc, "key", { combo: "win+up" }, (s) => front(s).state === "max"); good(pc, "key", { combo: "win+down" }, (s) => front(s).state === "normal");
good(pc, "key", { combo: "alt+tab" }, (s) => front(s).app === "explorer"); good(pc, "key", { combo: "alt+f4" }, (s) => !s.wins.some((w) => w.app === "explorer"));
good(pc, "key", { combo: "win+d" }, (s) => s.wins.every((w) => w.state === "min")); good(pc, "key", { combo: "win+shift+s" }, (s) => front(s).app === "snip");
good(pc, "key", { combo: "ctrl+shift+esc" }, (s) => front(s).app === "taskmgr"); good(pc, "key", { combo: "PrtScn" }, (s) => s.clip.now.image);
["win", "win+v", "win+a", "win+n", "win+tab", "win+z"].forEach((c) => good(pc, "key", { combo: c }, (s) => s.log[s.log.length - 1][1].combo === c));
good(pc, "key", { combo: "win+ctrl+d" }); good(pc, "key", { combo: "win+l" }, (s) => s.power === "lock"); no(pc, "key", { combo: "win+e" });
no(pcWith(), "key", { combo: "win+q+q" });
pc = pcWith({ open: ["notepad"] }); pc.act("note_type", { text: "ab" });
good(pc, "key", { combo: "ctrl+z" }, (s) => front(s).data.text === "");
let heard = [];
pc = pcWith(); pc.on((n) => heard.push(n)); pc.act("key", { combo: "win+e" }); pc.act("open", { app: "paint" });
ok(heard.join() === "key", "on() fires once per good act: " + heard);

/* every action of the machine is tested; these cannot fail once the PC is on */
const never = ["show_desktop", "bin_restore_", "startup_"];
W.ACTIONS.forEach((a) => { ok(covered.good.has(a), "no good case for " + a); });
W.ACTIONS.forEach((a) => { if (!covered.bad.has(a) && !never.includes(a)) { pc = pcWith({ power: "off" }); if (a === "power_on") { pc = pcWith(); } no(pc, a, {}); } });

/* checks: a passing and a failing case for each type */
pc = pcWith({ open: [["explorer", { path: "Documents" }], "notepad"], before: [["delete", { paths: "Downloads/trailer.mp4" }], ["printer_add", { name: "Office printer" }]] });
ok(!pc.s.log.length, "before is not logged");
pc.act("desk_new"); pc.act("copy_text", { text: "Hello There" });
const yes = [
  { type: "file", path: "documents/ROTA.txt", is: "file", has: ["monday", "NOOR  and riley"], lacks: "Tuesday" },
  { type: "file", path: "Documents", is: "dir" }, { type: "file", path: "Desktop/Welcome.txt", exact: "welcome to moonlight cinema, riley! this is your practice PC. ask Noor if you get stuck." },
  { type: "gone", path: "Downloads/trailer.mp4" }, { type: "in_bin", name: "trailer.mp4" }, { type: "count", path: "Documents", n: 4 }, { type: "count", path: "Documents", n: 2, is: "dir" },
  { type: "window", app: "explorer", path: "documents" }, { type: "window", app: "notepad", front: true, state: "normal", snap: null, desk: 0 }, { type: "window", app: "calc", open: false }, { type: "closed", app: "calc" },
  { type: "is", what: "set.dark", lacks: "x" }, { type: "is", what: "set.theme", is: "LIGHT" }, { type: "is", what: "set.volume", min: 10, max: 60 }, { type: "is", what: "taskbar", has: "mail" }, { type: "is", what: "taskbar", lacks: "paint" },
  { type: "is", what: "desks", len: 2 }, { type: "is", what: "dev.printers[name=Office printer].def", is: false }, { type: "is", what: "dev.printers", has: "box office printer" }, { type: "is", what: "clip.now.text", is: "hello there" },
  { type: "did", act: "copy_text" }, { type: "did", act: "copy_text", args: { text: "hello there" }, min: 1 }
];
const not = [
  { type: "file", path: "Documents/Rota.txt", has: "Tuesday" }, { type: "file", path: "Documents", is: "file" }, { type: "file", path: "no.txt" }, { type: "file", path: "Desktop/Welcome.txt", exact: "Welcome" }, { type: "file", path: "Documents/Rota.txt", lacks: "Monday" },
  { type: "gone", path: "Documents/Rota.txt" }, { type: "in_bin", name: "Rota.txt" }, { type: "count", path: "Documents", n: 3 }, { type: "count", path: "Nowhere", n: 0 },
  { type: "window", app: "explorer", front: true }, { type: "window", app: "calc" }, { type: "window", app: "notepad", state: "max" }, { type: "window", app: "notepad", snap: "left" }, { type: "window", app: "notepad", desk: 1 }, { type: "window", app: "explorer", path: "Music" }, { type: "window", app: "notepad", open: false }, { type: "closed", app: "notepad" },
  { type: "is", what: "set.theme", is: "dark" }, { type: "is", what: "set.volume", min: 60 }, { type: "is", what: "set.volume", max: 20 }, { type: "is", what: "taskbar", has: "paint" }, { type: "is", what: "taskbar", lacks: "mail" }, { type: "is", what: "desks", len: 1 },
  { type: "is", what: "dev.printers[name=Moon].def", is: false }, { type: "did", act: "lock" }, { type: "did", act: "copy_text", min: 2 }, { type: "did", act: "copy_text", args: { text: "bye" } }, { type: "did", act: "delete" }, { type: "unknown" }
];
W.mark({ checks: yes }, pc).forEach((r, i) => ok(r.ok, "check should pass: " + JSON.stringify(yes[i])));
W.mark({ checks: not }, pc).forEach((r, i) => ok(!r.ok, "check should fail: " + JSON.stringify(not[i])));
ok(W.mark({ checks: [{ type: "closed", app: "notepad", fail: "Close it." }] }, pc)[0].message === "Close it.", "fail message");
pc.act("open", { app: "paint" });
ok(W.mark({ checks: [{ type: "did", act: "open", args: { app: "paint" }, any: true }] }, pc)[0].ok, "did any counts failed tries");
ok(!W.mark({ checks: [{ type: "did", act: "open", args: { app: "paint" } }] }, pc)[0].ok, "did without any");

/* save and load */
const saved = pc.save(), other = pcWith({ power: "off" }), keep = other.s;
ok(other.load(saved).ok && other.save() === saved && other.s === keep, "save and load round trip keeps the state");
ok(!other.load("nonsense").ok && !other.load("{}").ok && other.save() === saved, "bad saved text is refused");
good(other, "close", { app: "notepad" });

/* start options */
pc = pcWith({
  open: ["notepad", ["explorer", { path: "Documents/New" }]],
  files: { "Documents/New": null, "Documents/Deep/er/a.txt": "hi", "Pictures/Big.jpg": { kb: 999, date: "2026-01-01 10:00" }, "USB/s.txt": "stick", "OneDrive/n.txt": "n" },
  remove: ["Documents/Posters"], set: { theme: "dark", wifi: false },
  state: { dev: { screen2: true }, taskbar: ["calc"], apps: { paint: { on: true } } },
  before: [["copy_text", { text: "x" }]], do: [["lock", {}]]
});
ok(F(pc.s, "Documents/New").d && F(pc.s, "Documents/Deep/er/a.txt").t === "hi" && F(pc.s, "Documents/Deep/er").d, "files and folders are made");
ok(F(pc.s, "Pictures/Big.jpg").kb === 999 && F(pc.s, "OneDrive/n.txt").od === "local" && pc.s.dev.usb && F(pc.s, "USB").d, "file details");
ok(!F(pc.s, "Documents/Posters") && !F(pc.s, "Documents/Posters/Old poster.txt"), "remove takes the folder and what is in it");
ok(pc.s.set.theme === "dark" && !pc.s.net.online, "set");
ok(pc.s.dev.screen2 && pc.s.dev.printers.length === 1 && pc.s.taskbar.join() === "calc" && pc.s.apps.paint.on && pc.s.apps.paint.update === false, "state merges deeply, lists are replaced");
ok(pc.s.wins.length === 2 && pc.s.clip.now.text === "x" && !pc.s.log.length && pc.s.power === "on", "open and before, do is not run at the start");
ok(W.machine({ before: [["lock", {}], ["lock", {}]] }).startBad.length === 1 && W.machine({ open: ["paint"] }).startBad.length === 1, "startBad records start failures");
const solved = W.solve({ win: { do: [["open", { app: "calc" }], ["open", { app: "paint" }]] } });
ok(solved.bad.length === 1 && solved.bad[0].i === 1 && solved.s.wins.length === 1, "solve lists failed acts");
ok(W.APPS.explorer.name === "File Explorer" && W.KEYS.theme.values.includes("dark"), "catalogues");

console.log(`${count} tests, ${W.ACTIONS.length} actions (${covered.good.size} with a good case, ${covered.bad.size} with a bad case), ${yes.length} passing and ${not.length} failing checks, ${bad} problems`);
process.exit(bad ? 1 : 0);

/* The people, files and messages on the practice PC of the Computer Basics courses: Tess at Green Lane Community Garden (made up).
   A step asks for them with "world": "garden" (scripts/computer_course_lib.py adds it). js/win-run.js calls worlds.garden(state)
   on a new PC, before the step's own files, set and state. Without it the PC belongs to Moonlight Cinema (the Windows 11 course). */
(function (G) {
  "use strict";
  var Run = typeof module !== "undefined" && module.exports ? require("./win-run.js") : G.WinRun;

  Run.worlds.garden = function (s) {
    var NEW = "2026-10-09 14:05", fs = s.fs;
    Object.keys(fs).forEach(function (p) { if (!fs[p].d) { delete fs[p]; } });
    delete fs["Documents/Letters"]; delete fs["Documents/Posters"];
    function dir(p) { fs[p] = { d: true, kb: 0, date: "2026-10-01 09:00" }; }
    function txt(p, t, date) { fs[p] = { t: t, kb: Math.max(1, Math.ceil(t.length / 1024)), date: date || NEW }; if (/^OneDrive\//.test(p)) { fs[p].od = "local"; } }
    function other(p, kb, date) { fs[p] = { kb: kb, date: date || "2026-10-05 11:30" }; }
    dir("Documents/Letters"); dir("Documents/Garden");
    txt("Desktop/Welcome.txt", "Hello Tess!\nThis is your practice PC.\nClick anything you like. Nothing can break.\n", "2026-10-12 09:00");
    txt("Documents/Shopping list.txt", "To buy\nSeed trays\nPotting soil\nGarden gloves\n", "2026-10-08 16:20");
    txt("Documents/Letters/Thank you.txt", "Dear Mr Lee,\nThank you for mending the garden gate.\nFrom everyone at Green Lane\n", "2026-10-02 10:15");
    txt("Documents/Garden/Plant list.txt", "Planted this year\nTomatoes\nBeans\nSunflowers\n");
    txt("Documents/Garden/Open day.txt", "Open day\nSunday at 2 pm\nTea, cake and seeds\n", "2026-10-07 12:00");
    other("Downloads/IMG_2041.jpg", 3100, "2026-10-10 17:45");
    other("Pictures/Sunflowers.jpg", 2400); other("Pictures/Garden gate.jpg", 2900, "2026-09-28 18:00");
    other("Music/Birdsong.mp3", 4200); other("Videos/Open day.mp4", 26500);
    txt("OneDrive/Watering rota.txt", "Watering rota\nMonday: Tess\nThursday: Ivan\n");
    s.user = "Tess";
    s.accounts = [{ name: "Tess", kind: "administrator" }];
    s.set.background = "plain";
    s.notes = [{ id: 1, app: "mail", title: "Ivan", text: "Can you water the beans on Monday?" }];
    s.dev.printers = [{ name: "Home printer", def: true }];
    s.dev.found = { printers: ["Library printer"], bt: ["Tess's headphones"], wifi: [{ name: "Green-Lane-Home", secure: true, pass: "sunflower88" }, { name: "Cafe-Free", secure: false }] };
    s.net.wifi = s.net.last = "Green-Lane-Home";
    s.mail = [
      { id: "m1", from: "Ivan", addr: "ivan@greenlane.example", subject: "Watering", body: "Can you water the beans on Monday? Thanks, Ivan", link: "", scam: false, state: "in" },
      { id: "m2", from: "Parcel Office", addr: "help@parce1-office.example.net", subject: "URGENT: your parcel is on hold", body: "Pay a small fee in 1 hour or your parcel goes back. Click the link and type your card number.", link: "http://parce1-office.example.net/pay", scam: true, state: "in" }
    ];
  };
}(typeof window !== "undefined" ? window : globalThis));

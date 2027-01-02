// Tests for js/flash-make.js. Run: node scripts/test_flash_make.js
const M = require("../js/flash-make.js"), assert = require("assert");
const p = (text, lead) => ({ t: "p", text, lead }), li = (text) => ({ t: "li", text }), h = (text) => ({ t: "h", text, level: 1 }), row = (...cells) => ({ t: "row", cells });
const cards = (...b) => M.fromBlocks(b).map((c) => c.front + " | " + c.back);
const same = (got, want) => assert.deepStrictEqual(got, want);
same(cards(p("Router - a device that joins networks")), ["Router | A device that joins networks"]);
same(cards(p("RAM: temporary memory that loses its data without power.")), ["RAM | Temporary memory that loses its data without power."]);
same(cards(p("A switch is a device that sends data to one computer only.")), ["Switch | A device that sends data to one computer only."]);
same(cards(p("A device that joins two networks is called a router.")), ["Router | A device that joins two networks"]);
same(cards(p("CPU stands for central processing unit.")), ["What does CPU stand for? | Central processing unit"]);
same(cards(p("Router connects two networks together.", "Router")), ["Router | Connects two networks together."]);
same(cards(p("Q: What is a byte?"), p("A: 8 bits")), ["What is a byte? | 8 bits"]);
same(cards(p("1. What is a byte? 8 bits")), ["What is a byte? | 8 bits"]);
same(cards(h("Storage devices"), p("They keep data safe when the power is turned off.")), ["Storage devices | They keep data safe when the power is turned off."]);
same(cards(h("Input devices"), li("Mouse"), li("Keyboard"), li("Scanner")), ["Input devices | Mouse; Keyboard; Scanner"]);
same(cards(row("Term", "Meaning"), row("Byte", "8 bits"), row("Bit", "A 0 or a 1")), ["Byte | 8 bits", "Bit | A 0 or a 1"]);
same(cards(row("No.", "Word", "Unit", "Definition"), row("1", "Byte", "2", "8 bits"), row("2", "Bit", "2", "A 0 or a 1")), ["Byte | 8 bits", "Bit | A 0 or a 1"]);
// Things that must not become cards
same(cards(p("It is a good idea to save your work."), p("The mouse is broken."), p("For example: a mouse."), p("Homework: finish the sheet"), h("Introduction"), p("Welcome to this unit about the wide world of computing.")), []);
// Limits and repeats
assert(M.fromBlocks([p("Word - " + "One two three four five. ".repeat(20))])[0].back.split(" ").length <= 40);
const s = [{ cards: [{ front: "A router", back: "x" }, { front: "Hub", back: "y" }] }, { cards: [{ front: "router", back: "z" }, { front: "Bit", back: "b" }] }];
same(M.choose(s, 10).total, 3); same(M.choose(s, 2, true).cards.map((c) => c.front), ["A router", "Bit"]); same(M.choose(s, 2).cards.map((c) => c.front), ["A router", "Hub"]);
same(M.choose([{ cards: [{ front: "C++", back: "x" }, { front: "C", back: "y" }, { front: "C#", back: "y" }, { front: "<", back: "less" }, { front: ">", back: "more" }] }], 9).total, 5);
// Fill in the blank
same(M.cloze({ front: "Router", back: "A router joins networks." }), { front: "A _______ joins networks.", back: "Router" });
same(M.cloze({ front: "Router", back: "Joins networks." }), { front: "_______: joins networks.", back: "Router" });
same(M.cloze({ front: "Byte", back: "A byte is [[8]] bits" }), { front: "A byte is _______ bits", back: "8" });
same(M.fromLines("mouse\tinput\nprinter\toutput").length, 2); same(M.fromLines("This is a note.\nIt has no pairs.\nReally."), null);
// Key words as questions
const ask = (front, back, kind) => M.ask({ front, back, kind: kind || "term" });
same(ask("Linker", "Combines separate sections of code"), "What does a linker do?");
same(ask("Input device", "A device that sends data to a computer"), "What is an input device?");
same(ask("USB port", "A socket for cables"), "What does \u201cUSB port\u201d mean?");
same(ask("SD card", "A small memory card"), "What is an SD card?");
same(ask("Portability", "How easy a device is to carry"), "What is portability?");
same(ask("Smart card [smart cards]", "Card with a chip"), "What is a smart card?");
same(ask("Delete", "A key that removes text"), "What does \u201cDelete\u201d mean?");
same(ask("What is a byte?", "8 bits", "qa"), "What is a byte?"); same(ask("What is a byte", "8 bits"), "What is a byte?");
same(ask("Name two input devices", "Mouse and keyboard"), "Name two input devices"); same(ask("3 + 4", "7"), "3 + 4"); same(ask("", "x"), "");
same(ask("Rat\u00f3n", "Dispositivo que mueve el puntero por pantalla"), "Rat\u00f3n");
console.log("flash-make: all tests passed");

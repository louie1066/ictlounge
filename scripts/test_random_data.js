/* Tests the Random Data Generator's data sets: node scripts/test_random_data.js
   Makes every data set at every size and checks that the records are complete and that the values agree with each other. */
const R = require("../js/random-data-sets.js");
const SIZES = [100, 250, 500, 1000, 10000, 50000, 100000, 250000, 500000, 1000000];
const TODAYS = [R.dayOf(2026, 12, 25), R.dayOf(2027, 8, 31), R.dayOf(2028, 2, 29), R.dayOf(2026, 9, 1)];
let passed = 0; const failed = new Map();
function ok(test, what) { if (test) passed++; else failed.set(what, (failed.get(what) || 0) + 1); }
const day = s => Date.parse(s) / 864e5, c = s => Math.round(Number(s) * 100);
const EMPTY = new Set(["Return_Date", "Minutes_Waited", "Minutes_With_Patient", "Money_In", "Money_Out"]);
const CHECK = {
  students: (r, s) => { const age = (s.today - day(r.Date_of_Birth)) / 365.25; ok(age >= Number(r.Year_Group) + 3.99 && age <= Number(r.Year_Group) + 6.01, "student age fits the year group"); ok(r.Form.startsWith(String(r.Year_Group)), "form fits year"); ["English", "Maths", "Science", "Computing"].forEach(k => ok(r[k + "_Mark"] >= 0 && r[k + "_Mark"] <= 100, "mark 0 to 100")); },
  "shop-sales": (r, s) => { ok(c(r.Total) === Math.round(c(r.Unit_Price) * r.Quantity * (100 - r.Discount_Percent) / 100), "order total"); same(s, r.Customer_ID, r.First_Name + r.Last_Name + r.Country); same(s, r.Product, r.Unit_Price + r.Category); },
  staff: r => { ok(r.Annual_Pay >= 8000 && r.Annual_Pay <= 75000, "pay range"); ok((r.Contract === "Full-time") === (r.Hours_Per_Week === 40), "contract and hours"); },
  stock: r => { ok(c(r.Cost_Price) < c(r.Selling_Price), "cost below price"); ok((r.Reorder === "Yes") === (r.Number_in_Stock <= r.Reorder_Level), "reorder flag"); },
  "library-loans": (r, s) => { same(s, r.Member_ID, r.First_Name + r.Last_Name + r.Member_Type); same(s, r.Book_Title, r.Genre); ok(day(r.Due_Date) === day(r.Loan_Date) + 21, "due date"); ok((r.Status === "Returned") === (r.Return_Date !== ""), "returned has a date"); const end = r.Return_Date ? day(r.Return_Date) : s.today; ok(end >= day(r.Loan_Date) && end <= s.today, "return after loan"); ok(c(r.Fine) === Math.min(1000, Math.max(0, end - day(r.Due_Date)) * 20), "fine"); },
  "hotel-bookings": r => { ok(day(r.Check_Out) - day(r.Check_In) === r.Nights, "nights"); ok(c(r.Total_Cost) === c(r.Price_Per_Night) * r.Nights, "hotel total"); },
  "clinic-appointments": (r, s) => { same(s, r.Patient_ID, r.First_Name + r.Last_Name + r.Date_of_Birth); const d = new Date(r.Appointment_Date).getUTCDay(); ok(d > 0 && d < 6, "clinic on a weekday"); ok((r.Attended === "Yes") === (r.Minutes_Waited !== ""), "waited only if attended"); ok(day(r.Date_of_Birth) <= day(r.Appointment_Date), "born before appointment"); },
  "bank-transactions": (r, s) => { same(s, r.Account_ID, r.First_Name + r.Last_Name); ok((r.Money_In === "") !== (r.Money_Out === ""), "in or out"); const b = (s.bal[r.Account_ID] || 0) + c(r.Money_In) - c(r.Money_Out); s.bal[r.Account_ID] = b; ok(b === c(r.Balance) && b >= 0, "running balance"); },
  "weather-readings": (r, s) => { const h = day(r.Date) * 1440 + parseInt(r.Time, 10) * 60 + Number(r.Time.slice(3)); if (s.hour !== undefined) ok(h === s.hour + (s.n > 100000 ? 10 : 60), "readings evenly spaced"); s.hour = h; ok(r.Temperature_C > -25 && r.Temperature_C < 45, "temperature"); ok(r.Temperature_C !== "-0.0", "no minus zero"); ok((Number(r.Rainfall_mm) > 0) === /rain|Snow/.test(r.Conditions), "rain and conditions"); },
  "website-visits": r => ok(r.Pages_Viewed >= 1 && r.Seconds_on_Site > 0, "visit"),
  "game-scores": (r, s) => { same(s, r.Player, r.Country + r.Platform); ok(r.Score > 0 && r.Level >= 1 && r.Level <= 50, "score"); },
  "screen-time-survey": r => { const k = "Happy_With_Screen_Time_1_to_5"; ok(r[k] >= 1 && r[k] <= 5, "rating"); ok(r.Sleep_Hours >= 4 && r.Weekend_Hours > 0, "hours"); }
};
function same(s, key, value) { if (s.seen[key] === undefined) s.seen[key] = value; ok(s.seen[key] === value, "same details for one ID"); }
R.sets.forEach(set => SIZES.forEach((n, z) => {
  const today = TODAYS[z % TODAYS.length], seed = 1000 + z * 77, g = R.make(set.id, n, seed, today), s = { seen: {}, bal: {}, today, n }, ids = new Set(); let last = 0, len = R.make(set.id, n, 1, today).next()[0].length, size = 0, text = [];
  const dateCol = g.headers.find(h => /^(Order_Date|Loan_Date|Check_In|Appointment_Date|Date|Response_Date)$/.test(h));
  for (let i = 0; i < n; i++) {
    const v = g.next(), r = {}, l = R.line(v); size += l.length; if (i < 12) text.push(l);
    ok(v.length === g.headers.length, set.id + ": number of values");
    ok(l.split(",").length === g.headers.length && /^[\x20-\x7e]+\r\n$/.test(l), set.id + ": plain CSV line");
    g.headers.forEach((h, k) => { r[h] = v[k]; if (v[k] === "" ? !EMPTY.has(h) : /undefined|NaN|null|Infinity/.test(v[k]) || /^[=+@]/.test(v[k])) ok(false, set.id + ": bad value in " + h);
      if (/Date|Check_|Delivery/.test(h) && v[k] !== "") ok(/^\d{4}-\d\d-\d\d$/.test(v[k]), "date format"); });
    ids.add(v[0]); ok(v[0].length === len, set.id + ": IDs all the same length");
    if (dateCol) { const d = day(r[dateCol]); ok(d >= last && d <= today && (set.id === "weather-readings" || d >= today - 367), set.id + ": date order and range"); last = d; }
    CHECK[set.id](r, s);
  }
  ok(ids.size === n, set.id + ": every ID is different");
  const again = R.make(set.id, n, seed, today); ok(text.every(l => l === R.line(again.next())), set.id + ": same seed, same data");
  const other = R.make(set.id, n, seed + 1, today); ok(text.some(l => l !== R.line(other.next())), set.id + ": new seed, new data");
  if (n === 1000) console.log("\n" + set.id + "\n" + R.line(g.headers) + text.slice(0, 4).join(""));
  if (n === 100000 || n === 1000000) console.log((size / 1048576).toFixed(1) + " MB at " + n);
}));
// Messy data: the right number of rows, every mistake on the answer list, and the answers turn the file back into the clean copy
R.sets.forEach(set => SIZES.filter(n => n <= 250000).forEach((n, z) => {   // larger ones need more memory than this test should use
  const g = R.makeMessy(set.id, n, 500 + z, TODAYS[z % 4]), file = [], clean = [], kinds = {}, name = set.id + " messy: ";
  for (let i = 0; i < n; i++) { const x = g.next(); file.push(x.values.map(String)); if (x.clean) clean.push(x.clean.map(String)); }
  const plain = R.make(set.id, clean.length, 500 + z, TODAYS[z % 4]);
  ok(clean.every(r => R.line(r) === R.line(plain.next())), name + "clean copy is ordinary clean data");
  ok(new Set(clean.map(r => r[0])).size === clean.length, name + "clean copy has no repeats");
  const values = {}; clean.forEach(r => r.forEach((v, k) => (values[k] = values[k] || new Set()).add(v)));
  const fixed = file.map(r => r.slice()), gone = new Set(), before = file.map(r => R.line(r));
  g.answers.forEach(([row, id, column, kind, wrong, right]) => {
    kinds[kind] = (kinds[kind] || 0) + 1; const r = fixed[row - 2]; ok(r[0] === id, name + "answer points to the record");
    if (kind === "Repeated record") { ok(before.indexOf(before[row - 2], Math.max(0, row - 2 - 60)) < row - 2, name + "repeat is an exact copy of an earlier row"); gone.add(row - 2); return; }
    const k = g.headers.indexOf(column); ok(r[k] === String(wrong) && String(wrong) !== String(right), name + "answer shows the wrong value");
    if (kind !== "Empty value" && kind !== "Impossible value") ok(!values[k].has(String(wrong)), name + kind + " is never a correct value");
    r[k] = String(right);
  });
  ok(fixed.filter((r, i) => !gone.has(i)).map(R.line).join("") === clean.map(R.line).join(""), name + "answers repair the whole file");
  ok(Object.keys(kinds).length >= 7, name + n + " has at least 7 kinds: " + Object.keys(kinds)); ok(g.answers.length >= n * 0.1, name + "enough mistakes");
  if (n === 100) console.log(set.id, JSON.stringify(kinds)); if (n === 100 && set.id === "shop-sales") console.log(g.answers.map(R.line).join(""));
}));
console.log("\nPassed " + passed + ", failed " + [...failed.values()].reduce((a, b) => a + b, 0)); failed.forEach((n, k) => console.log("  FAILED " + k + " x" + n));
process.exit(failed.size ? 1 : 0);

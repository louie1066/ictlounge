/* Random Data Generator, part 1: the 12 data sets. No page code, so it also runs in Node (scripts/test_random_data.js).
   RandomData.make(id, count, seed, today) returns { headers, next } and next() gives the next record as a list of values.
   The same id, count, seed and day always give the same records, so the preview on the page is the start of the real file.
   Values that belong together agree: totals add up, dates are in a sensible order, and a customer keeps the same name.
   Dates are day numbers (days since 1 Jan 1970) until iso() writes them as 2026-12-25, which every spreadsheet reads the same way. */
(function (root) {
  "use strict";

  // ---------- Word lists (all people, companies and books are made up; plain letters only, so every program can read them) ----------
  function words(s) { return s.split(","); }
  var GIRLS = words("Aisha,Alice,Amara,Amelia,Ana,Anya,Bella,Bianca,Carmen,Chloe,Clara,Daisy,Elena,Ella,Emily,Emma,Eva,Fatima,Freya,Grace,Hana,Hannah,Ines,Isla,Ivy,Jade,Jasmine,Julia,Karen,Layla,Leah,Lily,Lucia,Lucy,Maria,Maya,Mei,Mia,Nadia,Naomi,Nina,Nora,Olivia,Priya,Rosa,Ruby,Sara,Sofia,Tara,Yuki,Zara,Zoe");
  var BOYS = words("Aaron,Adam,Ahmed,Alex,Amir,Andre,Arjun,Ben,Carlos,Chen,Daniel,David,Diego,Dylan,Eli,Ethan,Finn,George,Hamza,Harry,Henry,Hugo,Ibrahim,Isaac,Jack,Jacob,James,Kai,Kofi,Leo,Liam,Lucas,Luis,Marco,Mateo,Max,Mohammed,Nathan,Noah,Oliver,Omar,Oscar,Pedro,Ravi,Ryan,Samuel,Sanjay,Theo,Thomas,Tomas,Victor,Wei");
  var LAST = words("Adams,Ahmed,Ali,Allen,Andersen,Baker,Barnes,Bell,Bennett,Brown,Campbell,Carter,Chan,Chen,Clark,Collins,Cooper,Costa,Cruz,Davies,Diaz,Edwards,Evans,Fernandes,Fischer,Fisher,Garcia,Gomez,Green,Gupta,Hall,Harris,Hassan,Hill,Hughes,Hussain,Ito,Jackson,Johnson,Jones,Kaur,Khan,Kim,King,Kumar,Lam,Lee,Lewis,Li,Lopez,Martin,Mendes,Miller,Mitchell,Moore,Morgan,Morris,Muller,Murphy,Nakamura,Nguyen,Nowak,Okafor,Osei,Park,Parker,Patel,Pereira,Perez,Phillips,Price,Ramos,Reid,Roberts,Robinson,Rossi,Russell,Santos,Sato,Scott,Shah,Silva,Singh,Smith,Suzuki,Tan,Taylor,Thomas,Torres,Turner,Walker,Wang,Ward,Watson,White,Williams,Wilson,Wong,Wood,Wright,Yang,Young,Zhang");
  var COUNTRIES = words("Australia,Brazil,Canada,China,Egypt,France,Germany,India,Ireland,Italy,Japan,Kenya,Malaysia,Mexico,New Zealand,Nigeria,Portugal,Singapore,South Africa,Spain,Thailand,United Kingdom,United States");
  var SCHOOLS = words("Hillview School,Lakeside Academy,Oakfield School,Riverbank College,Westgate School");
  var COLOURS = words("Black,Blue,Green,Grey,Orange,Pink,Purple,Red,White,Yellow");
  // Category: [product, price in cents]. The shop sells each product at this price.
  var CATALOGUE = {
    "Clothing": [["Hoodie", 3200], ["T-Shirt", 1250], ["Jacket", 5800], ["Trainers", 6450], ["Cap", 995], ["Scarf", 1400]],
    "Electronics": [["Headphones", 4500], ["Keyboard", 2999], ["Mouse", 1599], ["Phone Case", 1200], ["Speaker", 5495], ["USB Cable", 650]],
    "Home": [["Cushion", 1500], ["Desk Lamp", 2450], ["Mug", 750], ["Blanket", 2800], ["Storage Box", 1150], ["Wall Clock", 1995]],
    "Sports": [["Football", 1800], ["Water Bottle", 899], ["Yoga Mat", 2200], ["Tennis Racket", 4950], ["Skipping Rope", 600], ["Sports Bag", 2750]],
    "Stationery": [["Notebook", 425], ["Pencil Case", 575], ["Ring Binder", 350], ["Pen Set", 699], ["Backpack", 3495], ["Calculator", 1099]],
    "Toys": [["Puzzle", 1350], ["Board Game", 2600], ["Teddy Bear", 1650], ["Building Blocks", 2995], ["Kite", 1100], ["Toy Robot", 3750]]
  };
  var CATEGORIES = Object.keys(CATALOGUE);
  // Department: [job title, lowest and highest full-time pay for a year]
  var JOBS = {
    "Customer Service": [["Service Adviser", 22000, 28000], ["Team Leader", 29000, 36000], ["Service Manager", 40000, 52000]],
    "Finance": [["Finance Assistant", 24000, 30000], ["Accountant", 36000, 52000], ["Finance Manager", 55000, 75000]],
    "Human Resources": [["HR Assistant", 23000, 29000], ["HR Officer", 31000, 40000], ["HR Manager", 46000, 62000]],
    "IT": [["Support Technician", 25000, 33000], ["Web Developer", 35000, 55000], ["Network Manager", 48000, 68000]],
    "Marketing": [["Marketing Assistant", 23000, 29000], ["Designer", 29000, 42000], ["Marketing Manager", 45000, 63000]],
    "Sales": [["Sales Assistant", 21000, 27000], ["Sales Executive", 28000, 42000], ["Sales Manager", 45000, 66000]],
    "Warehouse": [["Packer", 21000, 25000], ["Driver", 25000, 32000], ["Warehouse Manager", 38000, 50000]]
  };
  // Genre: [first words, last words]. "The Hidden Harbour". No last word is in two genres, so a title always has the same genre.
  var BOOKS = {
    "Adventure": [words("The Lost,The Hidden,The Golden,Beyond the,Race to the"), words("Island,Harbour,Mountain,Jungle,Compass,Canyon")],
    "Fantasy": [words("The Last,The Silver,The Whispering,Song of the,Keeper of the"), words("Dragon,Crown,Forest,Wizard,Kingdom,Lantern")],
    "Mystery": [words("The Silent,The Missing,The Midnight,Secret of the,Clue in the"), words("Letter,Clocktower,Portrait,Train,Attic,Garden")],
    "Science Fiction": [words("The First,The Distant,Escape from the,Children of the,Return to the"), words("Planet,Starship,Robot,Galaxy,Moon Base,Colony")],
    "Non-fiction": [words("All About,A Short History of,How to Understand,The World of,Exploring"), words("Oceans,Volcanoes,Computers,Bridges,Ancient Cities,Inventions")]
  };
  var SPENDING = [["Supermarket", "Food", 800, 9500], ["Coffee Shop", "Food", 250, 1200], ["Restaurant", "Food", 1200, 7500], ["Train Ticket", "Travel", 300, 4500], ["Fuel", "Travel", 2000, 7000],
    ["Electricity Bill", "Bills", 3500, 11000], ["Phone Bill", "Bills", 1000, 4000], ["Rent", "Bills", 45000, 95000], ["Clothes Shop", "Shopping", 1500, 12000], ["Online Shop", "Shopping", 500, 15000],
    ["Cinema", "Fun", 700, 3000], ["Gym", "Fun", 1500, 4500], ["Cash Machine", "Cash", 1000, 20000]];

  // ---------- Helpers ----------
  // A small, fast random number generator (mulberry32). The same seed always gives the same numbers.
  function generator(seed) {
    var s = seed >>> 0;
    return function () {
      s = (s + 0x6D2B79F5) >>> 0;
      var t = Math.imul(s ^ (s >>> 15), 1 | s);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  function tools(seed) {
    var rnd = generator(seed);
    var t = {
      rnd: rnd,
      int: function (lo, hi) { return lo + Math.floor(rnd() * (hi - lo + 1)); },
      pick: function (list) { return list[Math.floor(rnd() * list.length)]; },
      chance: function (percent) { return rnd() * 100 < percent; },
      // odds(["Card", 70, "Cash", 30]): Card 70 times in 100
      odds: function (pairs) {
        var total = 0, i;
        for (i = 1; i < pairs.length; i += 2) { total += pairs[i]; }
        var r = rnd() * total;
        for (i = 1; i < pairs.length; i += 2) { r -= pairs[i]; if (r < 0) { return pairs[i - 1]; } }
        return pairs[pairs.length - 2];
      },
      // Most values are near the middle and few are far away (a bell curve), kept between lo and hi
      bell: function (middle, spread, lo, hi) {
        var v = middle + spread * Math.sqrt(-2 * Math.log(1 - rnd())) * Math.cos(2 * Math.PI * rnd());
        return Math.min(hi, Math.max(lo, v));
      }
    };
    t.person = function () {
      var girl = t.chance(50);
      return { first: t.pick(girl ? GIRLS : BOYS), last: t.pick(LAST), gender: girl ? "Female" : "Male" };
    };
    return t;
  }
  // Helpers for thing number k of a kind (customer 12, book 7), so the same number always gets the same name
  function fixed(seed, k) { return tools((Math.imul(k + 1, 0x9E3779B1) ^ seed) >>> 0); }

  function pad(n, size) { return String(n).padStart(size, "0"); }
  function money(cents) { return (cents / 100).toFixed(2); }
  function iso(day) { return new Date(day * 86400000).toISOString().slice(0, 10); }
  function dayOf(y, m, d) { return Math.floor(Date.UTC(y, m - 1, d) / 86400000); }
  function clock(minutes) { return pad(Math.floor(minutes / 60), 2) + ":" + pad(minutes % 60, 2); }
  function weekend(day) { var d = (day + 4) % 7; return d === 0 || d === 6; }   // day 0 (1 Jan 1970) was a Thursday
  function email(p, n) { return (p.first + "." + p.last + n + "@example.com").toLowerCase(); }   // example.com is set aside for examples, so no real person gets the email

  // ---------- The data sets. rows(t, c) gets the helpers and { count, seed, today, spread } and returns a function that makes record i ----------
  // c.spread(i) shares the last 365 days out over all the records, in date order.
  var SETS = [
    { id: "students", name: "School students", about: "Year groups, attendance and test marks",
      headers: words("Student_ID,First_Name,Last_Name,Gender,Date_of_Birth,School,Year_Group,Form,Email,Attendance_Percent,English_Mark,Maths_Mark,Science_Mark,Computing_Mark"),
      rows: function (t, c) {
        var now = new Date(c.today * 86400000), start = now.getUTCFullYear() - (now.getUTCMonth() < 8 ? 1 : 0);   // school years start in September
        return function (i) {
          var p = t.person(), year = t.int(7, 11), born = dayOf(start - year - 5, 9, 1), ability = t.bell(62, 13, 15, 95);
          var mark = function () { return Math.round(t.bell(ability, 9, 0, 100)); };
          return ["S" + c.id(i), p.first, p.last, p.gender, iso(born + t.int(0, 364)), t.pick(SCHOOLS), year, year + t.pick(["A", "B", "C", "D"]), email(p, i + 1),
            t.bell(94, 5, 50, 100).toFixed(1), mark(), mark(), mark(), mark()];
        };
      } },
    { id: "shop-sales", name: "Online shop sales", about: "Orders, prices, discounts and totals",
      headers: words("Order_ID,Order_Date,Customer_ID,First_Name,Last_Name,Country,Category,Product,Unit_Price,Quantity,Discount_Percent,Total,Payment_Method,Status"),
      rows: function (t, c) {
        var customers = Math.max(20, Math.round(c.count / 4));
        return function (i) {
          var k = t.int(1, customers), f = fixed(c.seed, k), p = f.person(), country = f.pick(COUNTRIES);
          var day = c.spread(i), category = t.pick(CATEGORIES), item = t.pick(CATALOGUE[category]);
          var quantity = t.odds([1, 50, 2, 25, 3, 12, 4, 8, 5, 5]), discount = t.odds([0, 65, 5, 12, 10, 13, 20, 8, 25, 2]);
          var status = c.today - day < 4 ? t.odds(["Processing", 60, "Sent", 40]) : t.odds(["Delivered", 90, "Returned", 6, "Cancelled", 4]);
          return ["ORD" + c.id(i), iso(day), "C" + c.key(k, customers), p.first, p.last, country, category, item[0], money(item[1]), quantity, discount,
            money(Math.round(item[1] * quantity * (100 - discount) / 100)), t.odds(["Debit Card", 40, "Credit Card", 30, "Digital Wallet", 25, "Gift Card", 5]), status];
        };
      } },
    { id: "staff", name: "Company staff", about: "Departments, jobs, hours and pay",
      headers: words("Staff_ID,First_Name,Last_Name,Gender,Email,Department,Job_Title,Start_Date,Contract,Hours_Per_Week,Annual_Pay,Holiday_Days_Left"),
      rows: function (t, c) {
        return function (i) {
          var p = t.person(), department = t.odds(["Sales", 24, "Warehouse", 22, "Customer Service", 20, "IT", 12, "Marketing", 9, "Finance", 8, "Human Resources", 5]);
          var level = t.odds([0, 62, 1, 28, 2, 10]), job = JOBS[department][level], full = level === 2 || t.chance(75), hours = full ? 40 : t.pick([16, 20, 24, 30]);
          return ["E" + c.id(i), p.first, p.last, p.gender, email(p, i + 1), department, job[0], iso(c.today - t.int(10, 365 * 15)), full ? "Full-time" : "Part-time", hours,
            Math.round(t.int(job[1] / 500, job[2] / 500) * 500 * hours / 40), t.int(0, 25)];
        };
      } },
    { id: "stock", name: "Warehouse stock", about: "Products, suppliers and reorder levels",
      headers: words("Product_Code,Product,Colour,Category,Supplier,Cost_Price,Selling_Price,Number_in_Stock,Reorder_Level,Reorder,Last_Delivery,Warehouse"),
      rows: function (t, c) {
        var suppliers = words("Brightway Supplies,Corner Trading,Fernhill Goods,Harbour Wholesale,Northstar Imports,Summit Products");
        return function (i) {
          var category = t.pick(CATEGORIES), item = t.pick(CATALOGUE[category]), price = Math.round(item[1] * t.int(80, 130) / 500) * 5;
          var level = t.int(2, 20) * 5, stock = t.chance(4) ? 0 : t.int(1, level * 5);
          return ["P" + c.id(i), item[0], t.pick(COLOURS), category, t.pick(suppliers), money(Math.round(price * t.int(40, 65) / 100)), money(price), stock, level,
            stock <= level ? "Yes" : "No", iso(c.today - t.int(1, 180)), t.pick(["North", "South", "East", "West"])];
        };
      } },
    { id: "library-loans", name: "Library loans", about: "Books, due dates, returns and fines",
      headers: words("Loan_ID,Member_ID,First_Name,Last_Name,Member_Type,Book_Title,Genre,Loan_Date,Due_Date,Return_Date,Status,Fine"),
      rows: function (t, c) {
        var members = Math.max(20, Math.round(c.count / 8)), genres = Object.keys(BOOKS);
        return function (i) {
          var k = t.int(1, members), f = fixed(c.seed, k), p = f.person(), type = f.odds(["Adult", 45, "Child", 35, "Senior", 20]);
          var genre = t.pick(genres), title = t.pick(BOOKS[genre][0]) + " " + t.pick(BOOKS[genre][1]);
          var out = c.spread(i), due = out + 21, back = out + (t.chance(1) ? 9999 : t.chance(85) ? t.int(1, 21) : t.int(22, 45)), returned = back <= c.today;
          var late = Math.max(0, (returned ? back : c.today) - due);
          return ["L" + c.id(i), "M" + c.key(k, members), p.first, p.last, type, title, genre, iso(out), iso(due), returned ? iso(back) : "",
            returned ? "Returned" : late ? "Overdue" : "On loan", money(Math.min(1000, late * 20))];   // 0.20 for each day late, 10.00 at most
        };
      } },
    { id: "hotel-bookings", name: "Hotel bookings", about: "Guests, rooms, nights and costs",
      headers: words("Booking_ID,First_Name,Last_Name,Country,Room_Type,Adults,Children,Check_In,Nights,Check_Out,Price_Per_Night,Total_Cost,Breakfast,Booked_With"),
      rows: function (t, c) {
        var rooms = { "Single": [5500, 1, 0], "Double": [8500, 2, 0], "Twin": [8000, 2, 0], "Family": [12500, 2, 3], "Suite": [19500, 2, 2] };   // usual price, most adults, most children
        return function (i) {
          var p = t.person(), type = t.odds(["Single", 20, "Double", 38, "Twin", 15, "Family", 20, "Suite", 7]), room = rooms[type], day = c.spread(i), nights = t.odds([1, 25, 2, 28, 3, 18, 4, 10, 5, 7, 7, 9, 10, 3]);
          var month = new Date(day * 86400000).getUTCMonth(), price = Math.round(room[0] * (month === 6 || month === 7 || month === 11 ? 1.25 : 1) * t.int(90, 110) / 10000) * 100;   // July, August and December cost more
          return ["B" + c.id(i), p.first, p.last, t.pick(COUNTRIES), type, t.int(1, room[1]), type === "Family" ? t.int(1, 3) : t.int(0, room[2]), iso(day), nights, iso(day + nights),
            money(price), money(price * nights), t.chance(60) ? "Yes" : "No", t.odds(["Website", 45, "Travel App", 35, "Phone", 12, "Walk-in", 8])];
        };
      } },
    { id: "clinic-appointments", name: "Clinic appointments", about: "Patients, times, doctors and waiting",
      headers: words("Appointment_ID,Patient_ID,First_Name,Last_Name,Date_of_Birth,Appointment_Date,Appointment_Time,Reason,Seen_By,Attended,Minutes_Waited,Minutes_With_Patient"),
      rows: function (t, c) {
        var patients = Math.max(20, Math.round(c.count / 5)), doctors = words("Dr Bell,Dr Costa,Dr Khan,Dr Lee,Dr Okafor,Dr Rossi,Nurse Diaz,Nurse Evans");
        return function (i) {
          var k = t.int(1, patients), f = fixed(c.seed, k), p = f.person(), born = c.today - 366 - f.int(0, 365 * 88), day = c.spread(i);
          while (weekend(day)) { day -= 1; }   // the clinic is closed at weekends, so use the Friday
          var came = t.odds(["Yes", 88, "No", 6, "Cancelled", 6]), here = came === "Yes";
          return ["A" + c.id(i), "PT" + c.key(k, patients), p.first, p.last, iso(born), iso(day), clock(9 * 60 + 10 * t.int(0, 47)),
            t.odds(["Check-up", 35, "Vaccination", 15, "Blood test", 15, "Eye test", 12, "Test results", 13, "Physiotherapy", 10]), t.pick(doctors), came,
            here ? Math.round(t.bell(14, 9, 0, 75)) : "", here ? Math.round(t.bell(12, 4, 3, 40)) : ""];
        };
      } },
    { id: "bank-transactions", name: "Bank transactions", about: "Money in, money out and balances",
      headers: words("Transaction_ID,Date,Account_ID,First_Name,Last_Name,Description,Category,Money_In,Money_Out,Balance"),
      rows: function (t, c) {
        var accounts = Math.max(5, Math.round(c.count / 80)), balances = {};
        return function (i) {
          var k = t.int(1, accounts), f = fixed(c.seed, k), p = f.person(), what, into = 0, out = 0, old = balances[k];
          if (old === undefined) { what = ["Opening Deposit", "Income"]; into = t.int(20, 300) * 1000; old = 0; }   // the first record of an account, so every balance can be checked
          else {
            what = t.pick(SPENDING); out = t.int(what[2], what[3]);
            if (out > old || t.chance(10)) { out = 0; what = old < 100000 || t.chance(60) ? ["Wages", "Income"] : ["Refund", "Income"]; into = what[0] === "Wages" ? t.int(1200, 3200) * 100 : t.int(500, 8000); }
          }
          balances[k] = old + into - out;
          return ["T" + c.id(i), iso(c.spread(i)), "ACC" + c.key(k, accounts), p.first, p.last, what[0], what[1], into ? money(into) : "", out ? money(out) : "", money(balances[k])];
        };
      } },
    { id: "weather-readings", name: "Weather station", about: "Temperature, wind and rain readings",
      headers: words("Reading_ID,Date,Time,Temperature_C,Humidity_Percent,Pressure_hPa,Wind_Speed_kmh,Wind_Direction,Rainfall_mm,Conditions"),
      rows: function (t, c) {
        var step = c.count > 100000 ? 10 : 60, part = step / 60, first = c.today * 1440 - c.count * step, warm = 0, wet = 0, wind = 14;   // one reading an hour (every 10 minutes in the largest files), ending late yesterday
        var keepWarm = Math.pow(0.97, part), keepWet = Math.pow(0.95, part), keepWind = Math.pow(0.9, part), jump = Math.sqrt(part);   // readings closer together change less
        return function (i) {
          var minute = first + i * step, day = Math.floor(minute / 1440), h = (minute - day * 1440) / 60;
          warm = warm * keepWarm + jump * t.bell(0, 0.8, -3, 3); wet = wet * keepWet + jump * t.bell(0, 0.3, -1, 1); wind = Math.max(0, wind * keepWind + 14 * (1 - keepWind) + jump * t.bell(0, 3, -8, 8));   // each reading is close to the one before
          var season = Math.cos((day - dayOf(2000, 7, 25)) / 365.25 * 2 * Math.PI), temp = 11 + 8 * season + 3.5 * Math.cos((h - 15) / 24 * 2 * Math.PI) + warm;
          var rain = wet > 0.9 ? Math.round((wet - 0.9) * t.int(5, 40)) / 10 : 0;
          var sky = rain ? (temp < 1 ? "Snow" : rain > 2 ? "Heavy rain" : "Light rain") : wet > 0.3 ? "Cloudy" : wet > -0.4 ? "Partly cloudy" : "Clear";
          return ["R" + c.id(i), iso(day), clock(minute - day * 1440), (Math.round(temp * 10) / 10 + 0).toFixed(1), Math.round(Math.min(100, Math.max(25, 68 + wet * 14 - (temp - 11) * 0.9 + t.int(-4, 4)))),
            Math.round(1014 - wet * 9 + t.int(-2, 2)), wind.toFixed(1), t.odds(["N", 8, "NE", 8, "E", 7, "SE", 9, "S", 15, "SW", 25, "W", 18, "NW", 10]), rain.toFixed(1), sky];
        };
      } },
    { id: "website-visits", name: "Website visits", about: "Pages, devices, browsers and time spent",
      headers: words("Visit_ID,Date,Time,Country,Device,Browser,Came_From,First_Page,Pages_Viewed,Seconds_on_Site,New_Visitor,Signed_Up"),
      rows: function (t, c) {
        return function (i) {
          var device = t.odds(["Phone", 58, "Computer", 35, "Tablet", 7]), fresh = t.chance(65), pages = t.odds([1, 42, 2, 20, 3, 14, 4, 9, 5, 6, 6, 4, 8, 3, 12, 2]);
          return ["V" + c.id(i), iso(c.spread(i)), clock(Math.round(t.bell(15 * 60, 280, 0, 1439))), t.pick(COUNTRIES), device,
            t.odds(["Chrome", 62, "Safari", 22, "Edge", 8, "Firefox", 6, "Other", 2]), t.odds(["Search engine", 48, "Typed address", 22, "Social media", 18, "Another website", 8, "Email", 4]),
            t.odds(["Home", 40, "Products", 22, "Blog", 18, "Offers", 12, "Help", 5, "Contact", 3]), pages, Math.round(pages * t.bell(45, 22, 4, 160)), fresh ? "Yes" : "No", pages > 2 && t.chance(12) ? "Yes" : "No"];
        };
      } },
    { id: "game-scores", name: "Video game scores", about: "Players, levels, scores and results",
      headers: words("Game_ID,Date,Player,Country,Platform,Mode,Level,Score,Accuracy_Percent,Minutes_Played,Result"),
      rows: function (t, c) {
        var players = Math.max(20, Math.round(c.count / 10)), a = words("Pixel,Turbo,Cosmic,Shadow,Lucky,Rapid,Frosty,Mega,Neon,Sneaky"), b = words("Panda,Falcon,Wizard,Rocket,Tiger,Ninja,Comet,Otter,Knight,Fox");
        return function (i) {
          var k = t.int(1, players), f = fixed(c.seed, k), name = f.pick(a) + f.pick(b) + k, country = f.pick(COUNTRIES), platform = f.odds(["Console", 38, "Computer", 34, "Phone", 28]), skill = f.bell(50, 15, 10, 95);
          var level = Math.max(1, Math.round(t.bell(skill / 2, 6, 1, 50))), accuracy = t.bell(skill + 5, 9, 5, 99), mins = t.int(4, 45);
          return ["G" + c.id(i), iso(c.spread(i)), name, country, platform, t.odds(["Solo", 45, "Team", 35, "Time Trial", 20]), level, Math.round(level * 180 + accuracy * 35 + mins * t.int(20, 60)) * 10,
            accuracy.toFixed(1), mins, t.odds(["Win", skill, "Loss", 95 - skill, "Draw", 5])];
        };
      } },
    { id: "screen-time-survey", name: "Screen time survey", about: "Answers about devices, hours and sleep",
      headers: words("Response_ID,Response_Date,Age,Gender,Country,Main_Device,Main_Use,Weekday_Hours,Weekend_Hours,Sleep_Hours,Takes_Breaks,Happy_With_Screen_Time_1_to_5"),
      rows: function (t, c) {
        return function (i) {
          var age = t.int(11, 70), young = age < 25, week = Math.round(t.bell(young ? 4.6 : 3.6, 1.6, 0.5, 12) * 2) / 2, end = Math.round(Math.min(14, Math.max(0.5, week + t.bell(1.2, 1.3, -2, 5))) * 2) / 2;
          var sleep = Math.round(t.bell((age < 18 ? 9 : 7.8) - week * 0.12, 0.8, 4, 11) * 2) / 2;
          return ["Q" + c.id(i), iso(c.spread(i)), age, t.pick(["Female", "Male"]), t.pick(COUNTRIES), t.odds(["Phone", 60, "Computer", 18, "Tablet", 12, "Games Console", 10]),
            t.odds(young ? ["Videos", 30, "Social media", 28, "Games", 24, "School or work", 18] : ["School or work", 32, "Videos", 26, "Social media", 20, "News", 14, "Games", 8]),
            week, end, sleep, t.odds(["Always", 15, "Sometimes", 55, "Never", 30]), Math.round(t.bell(4.6 - week * 0.35, 0.9, 1, 5))];
        };
      } }
  ];

  function find(id) { return SETS.filter(function (s) { return s.id === id; })[0]; }

  function make(id, count, seed, today) {
    var set = find(id), i = 0, t = tools(seed);
    var row = set.rows(t, { count: count, seed: seed, today: today,
      // ID numbers in one file all have the same number of digits, so they sort correctly as text
      id: function (k) { return pad(k + 1, Math.max(6, String(count).length)); },
      key: function (k, most) { return pad(k, Math.max(5, String(most).length)); },
      spread: function (k) { return today - 364 + Math.floor((k + t.rnd()) / count * 365); } });
    return { headers: set.headers, next: function () { return row(i++); } };
  }

  // ---------- Messy data ----------
  // About 1 record in 10 gets one mistake, and about 1 in 50 is repeated further down. The kinds take turns, so even 100 records have all of them.
  var KINDS = ["Empty value", "Extra spaces", "Wrong capitals", "Spelling mistake", "Different date format", "Impossible value", "Short form"];
  var MAY_BE_EMPTY = words("Return_Date,Minutes_Waited,Minutes_With_Patient,Money_In,Money_Out");   // clean data has gaps here, so a new gap could not be spotted
  var NO_SPELLING = words("First_Name,Last_Name,Book_Title,Player");                                 // nobody could tell that a name is spelt wrongly
  var SHORT = { "Yes": "Y", "No": "N", "Female": "F", "Male": "M", "United Kingdom": "UK", "United States": "USA", "Full-time": "FT", "Part-time": "PT", "Science Fiction": "Sci-Fi", "Partly cloudy": "Part cloudy", "Supermarket": "Super Mkt" };
  function minus(t, v) { return Number(v) ? "-" + v : ""; }
  function between(lo, hi) { return function (t) { return t.int(lo, hi); }; }
  // Column: a value that cannot be true, such as a test mark of 640 out of 100
  var IMPOSSIBLE = { English_Mark: between(120, 990), Maths_Mark: between(120, 990), Science_Mark: between(120, 990), Computing_Mark: between(120, 990), Quantity: minus, Hours_Per_Week: between(200, 400), Number_in_Stock: minus,
    Fine: function (t) { return "-" + money(t.int(1, 20) * 20); }, Nights: minus, Minutes_With_Patient: between(1500, 9000), Money_In: minus, Money_Out: minus, Humidity_Percent: between(120, 990), Seconds_on_Site: minus,
    Accuracy_Percent: between(120, 990), Age: between(150, 900), Weekday_Hours: between(25, 90) };

  // The wrong value for one cell, or "no" if this kind of mistake does not fit the cell
  function spoil(t, kind, column, v) {
    var text = /^[A-Za-z][A-Za-z' -]{2,}$/.test(v), no = null, out;
    if (kind === "Empty value") { return MAY_BE_EMPTY.indexOf(column) < 0 ? "" : no; }
    if (kind === "Extra spaces") { return text ? t.pick([" " + v, v + " ", "  " + v, v.indexOf(" ") > 0 ? v.replace(" ", "  ") : v + "  "]) : no; }
    if (kind === "Wrong capitals") { return text ? (out = t.chance(50) ? v.toUpperCase() : v.toLowerCase()) !== v ? out : no : no; }
    if (kind === "Different date format") { return /^\d{4}-\d\d-(1[3-9]|2\d|3\d)$/.test(v) ? v.split("-").reverse().join(".") : no; }   // days 13 to 31 only, so day and month cannot be mixed up
    if (kind === "Short form") { return SHORT[v] || no; }
    if (kind === "Impossible value") { return v !== "" && IMPOSSIBLE[column] ? String(IMPOSSIBLE[column](t, v)) || no : no; }
    if (!text || v.length < 4 || NO_SPELLING.indexOf(column) >= 0) { return no; }
    var spots = [];                                               // spelling mistake: two letters swap places
    for (var i = 1; i < v.length - 1; i++) { if (/^[a-z]{2}$/.test(v.substr(i, 2)) && v[i] !== v[i + 1]) { spots.push(i); } }
    if (!spots.length) { return no; }
    i = t.pick(spots);
    return v.slice(0, i) + v[i + 1] + v[i] + v.slice(i + 2);
  }

  // Like make(), but the file has mistakes. next() returns { values, clean }: the row for the messy file, and the same row without
  // mistakes (null for a repeated record, which the clean copy leaves out). answers fills up with one row for each mistake.
  function makeMessy(id, count, seed, today) {
    var t = tools((seed ^ 0x5BD1E995) >>> 0), repeats = Math.max(2, Math.round(count / 50)), total = count - repeats, data = make(id, total, seed, today);
    var block = Math.floor(total / repeats), source = {}, after = {}, bad = {}, kept = {}, i = 0, waiting = null, fileRow = 1, turn = 0, answers = [];
    for (var b = 0; b < repeats; b++) {                           // in each block, a record from the first half comes back in the second half
      var from = b * block + t.int(0, Math.floor(block / 2) - 1);
      source[from] = true; after[b * block + t.int(Math.floor(block / 2), block - 1)] = from;
    }
    for (var g = 0; g + 10 <= total; g += 10) {                   // one mistake in each group of 10 records
      var r; do { r = g + t.int(0, 9); } while (source[r]);       // a repeated record has no other mistake
      bad[r] = true;
    }
    function note(row, column, kind, wrong, right) { answers.push([fileRow, row[0], column, kind, wrong, right]); }
    function damage(row) {
      for (var tries = 0; tries < KINDS.length; tries++) {        // a kind that does not fit this record is passed over
        var kind = KINDS[turn++ % KINDS.length], order = [];
        for (var c = 1; c < row.length; c++) {
          var wrong = spoil(t, kind, data.headers[c], String(row[c]));
          if (wrong !== null) { order.push([c, wrong]); }
        }
        if (order.length) {
          var hit = t.pick(order), out = row.slice();
          out[hit[0]] = hit[1]; note(row, data.headers[hit[0]], kind, hit[1], row[hit[0]]);
          return out;
        }
      }
      return row;
    }
    return { headers: data.headers, answers: answers, answerHeaders: words("Row_in_File,Record_ID,Column,Mistake,Value_in_File,Correct_Value"),
      next: function () {
        fileRow++;                                                // row 1 of the file is the headings
        if (waiting) { var again = waiting; waiting = null; note(again, "All", "Repeated record", "", "Delete this row"); return { values: again, clean: null }; }
        var row = data.next(), n = i++;
        if (source[n]) { kept[n] = row; }
        if (after[n] !== undefined) { waiting = kept[after[n]]; delete kept[after[n]]; }
        return { values: bad[n] ? damage(row) : row, clean: row };
      } };
  }

  // One line of a CSV file. Quotes go round any value that holds a comma, a quote or a new line.
  function line(values) {
    return values.map(function (v) { v = String(v); return /[",\r\n]/.test(v) ? '"' + v.replace(/"/g, '""') + '"' : v; }).join(",") + "\r\n";
  }

  var api = { sets: SETS, find: find, make: make, makeMessy: makeMessy, line: line, dayOf: dayOf };
  if (typeof module !== "undefined" && module.exports) { module.exports = api; } else { root.RandomData = api; }
})(this);

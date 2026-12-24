/* Page behaviour: header show/hide on scroll, and guide search on the home page. */
(function () {
  var THRESHOLD = 80; // px scrolled before the header starts to hide

  // 0. Start every page at the top, unless the link points to a #section.
  //    "manual" stops the browser restoring an old scroll position on load.
  if ("scrollRestoration" in history) {
    history.scrollRestoration = "manual";
  }
  if (!window.location.hash) {
    window.scrollTo(0, 0);
  }

  // 1. Header: hide the whole header (brand row and category row) when scrolling down,
  //    show it again when scrolling up. Only a class changes; CSS does the sliding.
  //    It stays visible while the search panel is open or a header control has keyboard focus.
  //    Only keyboard focus counts (:focus-visible): after a tap or click on the hamburger or the
  //    search button focus stays on that button, and that must not stop the header hiding.
  var header = document.querySelector(".site-header");
  if (header) {
    var lastY = window.scrollY;
    var upDistance = 0; // px scrolled up since the last downward scroll
    var SHOW_AFTER = 60; // px of upward scrolling before the header comes back
    var ticking = false;
    var searchPanel = document.getElementById("site-search");

    function updateHeader() {
      var y = window.scrollY;
      var keyboardFocus;
      try {
        keyboardFocus = !!header.querySelector(":focus-visible");
      } catch (e) {
        keyboardFocus = header.contains(document.activeElement); // very old browsers
      }
      var moreOpen = document.getElementById("nav-more-panel");
      var groupOpen = header.querySelector(".nav-group-panel.is-open");
      var keepOpen = (searchPanel && !searchPanel.hidden) || keyboardFocus || (moreOpen && !moreOpen.hidden) || groupOpen;
      if (y > lastY) {
        upDistance = 0; // scrolling down: start counting again
        if (y > THRESHOLD && !keepOpen) header.classList.add("nav-hidden");
      } else if (y < lastY) {
        // Scrolling up: show the header only after a deliberate scroll up (SHOW_AFTER px in one
        // direction) or when near the top. Tiny upward jumps (a late-loading image, a trackpad
        // bounce) no longer make it pop back in.
        upDistance += lastY - y;
        if (upDistance >= SHOW_AFTER || y <= THRESHOLD) header.classList.remove("nav-hidden");
      }
      // Lets CSS move the sticky "In this unit" box up when the category row is hidden (styles.css).
      document.documentElement.classList.toggle("nav-row-hidden", header.classList.contains("nav-hidden"));
      lastY = Math.max(y, 0);
      ticking = false;
    }

    window.addEventListener(
      "scroll",
      function () {
        if (!ticking) {
          window.requestAnimationFrame(updateHeader);
          ticking = true;
        }
      },
      { passive: true }
    );

    // Keyboard users must be able to reach the header links:
    // if focus enters the header, show it again.
    header.addEventListener("focusin", function () {
      header.classList.remove("nav-hidden");
    });
  }

  // 1b. Category row: on small screens it scrolls sideways and a new page would start it back at
  //     the left. Remember where it was when a category is pressed, restore that on the next page,
  //     and make sure the current category is in view.
  var navRow = document.querySelector(".nav-row");
  if (navRow) {
    try {
      var savedScroll = sessionStorage.getItem("fixwiseNavScroll");
      if (savedScroll !== null) navRow.scrollLeft = parseInt(savedScroll, 10) || 0;
    } catch (e) {}

    var activeChip = navRow.querySelector('[aria-current="page"]');
    if (activeChip) {
      var chipLeft = activeChip.offsetLeft;
      var chipRight = chipLeft + activeChip.offsetWidth;
      if (chipLeft < navRow.scrollLeft) {
        navRow.scrollLeft = chipLeft - 16;
      } else if (chipRight > navRow.scrollLeft + navRow.clientWidth) {
        navRow.scrollLeft = chipRight - navRow.clientWidth + 16;
      }
    }

    navRow.addEventListener("click", function () {
      try {
        sessionStorage.setItem("fixwiseNavScroll", String(navRow.scrollLeft));
      } catch (e) {}
    });
  }

  // 1b2. Tablet and up: show as many category chips as fit on one line and move the rest into a
  //      "More" dropdown at the end of the row. Runs again whenever the window size changes.
  var tabRow = document.querySelector(".nav-row");
  var moreWrap = document.getElementById("nav-more");
  var moreBtn = document.getElementById("navMoreBtn");
  var morePanel = document.getElementById("nav-more-panel");
  //      Not used while the row has category groups (.nav-group): the groups keep the row short, and
  //      this code would otherwise move the Home chip to the end of the row.
  if (tabRow && moreWrap && moreBtn && morePanel && !tabRow.querySelector(".nav-group")) {
    var wide = window.matchMedia("(min-width: 768px)");
    var allChips = Array.prototype.slice.call(tabRow.querySelectorAll(":scope > .nav-chip"));

    function setMore(open) {
      morePanel.hidden = !open;
      moreBtn.setAttribute("aria-expanded", open ? "true" : "false");
    }

    function layoutNav() {
      // Start from "everything in the row", then move chips from the end while they do not fit.
      setMore(false);
      allChips.forEach(function (chip) {
        tabRow.insertBefore(chip, moreWrap);
      });
      moreWrap.hidden = true;
      moreBtn.classList.remove("is-current");
      if (!wide.matches) return; // phones use the slide-in menu instead

      var style = window.getComputedStyle(tabRow);
      var gap = parseFloat(style.columnGap) || 8;
      var available = tabRow.clientWidth - parseFloat(style.paddingLeft) - parseFloat(style.paddingRight);
      var widths = allChips.map(function (chip) { return chip.offsetWidth; });
      var total = widths.reduce(function (sum, w) { return sum + w; }, 0) + gap * (allChips.length - 1);
      if (total <= available) return; // everything fits: no dropdown needed

      moreWrap.hidden = false;
      var room = available - moreWrap.offsetWidth - gap;
      for (var i = allChips.length - 1; i >= 0 && total > room; i--) {
        total -= widths[i] + gap;
        morePanel.insertBefore(allChips[i], morePanel.firstChild);
      }
      moreBtn.classList.toggle("is-current", !!morePanel.querySelector('[aria-current="page"]'));
    }

    moreBtn.addEventListener("click", function () {
      setMore(morePanel.hidden);
    });
    document.addEventListener("click", function (event) {
      if (!morePanel.hidden && !event.target.closest("#nav-more")) setMore(false);
    });
    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && !morePanel.hidden) {
        setMore(false);
        moreBtn.focus();
      }
    });

    layoutNav();
    window.addEventListener("resize", layoutNav);
    window.addEventListener("load", layoutNav);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(layoutNav);
  }

  // 1b3. Tablet and up: each category group in the row is a button that opens a panel of its
  //      categories (the CSS shows the panel when it has the class is-open). Only one panel is open
  //      at a time. A click elsewhere, Escape, or tabbing out of the group closes it.
  var groupButtons = Array.prototype.slice.call(document.querySelectorAll(".nav-group-btn"));
  if (groupButtons.length) {
    function setGroup(button, open) {
      var panel = document.getElementById(button.getAttribute("aria-controls"));
      if (!panel) return;
      panel.classList.toggle("is-open", open);
      button.setAttribute("aria-expanded", open ? "true" : "false");
      // A panel opens from its chip's left edge. When that would run past the right edge of the screen (tablets, narrow
      // laptops), slide it left just far enough to keep a 12px margin.
      panel.style.transform = "";
      if (open) {
        var over = panel.getBoundingClientRect().right - (document.documentElement.clientWidth - 12);
        if (over > 0) panel.style.transform = "translateX(-" + Math.ceil(over) + "px)";
      }
    }

    function closeGroups(except) {
      groupButtons.forEach(function (button) {
        if (button !== except) setGroup(button, false);
      });
    }

    groupButtons.forEach(function (button) {
      button.addEventListener("click", function () {
        var willOpen = button.getAttribute("aria-expanded") !== "true";
        closeGroups(button);
        setGroup(button, willOpen);
      });
    });
    // Courses and Tools panels (desktop): a row for each course or tool group on the left. Hovering, clicking or
    // tabbing to a row shows its units or tools on the right (the list with the same id as the row gets .is-active).
    // Only the rows in the same panel change.
    var splitTabs = Array.prototype.slice.call(document.querySelectorAll(".nav-split-tab"));
    splitTabs.forEach(function (tab) {
      var select = function () {
        var panel = tab.closest(".nav-group-panel");
        if (!panel) return;
        panel.querySelectorAll(".nav-split-tab").forEach(function (other) {
          var on = other === tab;
          other.setAttribute("aria-expanded", on ? "true" : "false");
          other.classList.toggle("is-active", on);
          var list = document.getElementById(other.getAttribute("aria-controls"));
          if (list) list.classList.toggle("is-active", on);
        });
      };
      tab.addEventListener("mouseenter", select);
      tab.addEventListener("focus", select);
      // A row that is a link (Tools) goes to its category on the Tools page when clicked. On a touch screen there is no
      // hover, so the first tap only shows the row's tools on the right; tapping the same row again follows the link.
      tab.addEventListener("click", function (event) {
        if (tab.tagName === "A" && window.matchMedia("(hover: none)").matches && !tab.classList.contains("is-active")) {
          event.preventDefault();
        }
        select();
      });
    });
    document.addEventListener("click", function (event) {
      if (!event.target.closest(".nav-group")) closeGroups(null);
    });
    document.addEventListener("focusin", function (event) {
      if (!event.target.closest(".nav-group")) closeGroups(null);
    });
    document.addEventListener("keydown", function (event) {
      if (event.key !== "Escape") return;
      var openButton = groupButtons.filter(function (button) {
        return button.getAttribute("aria-expanded") === "true";
      })[0];
      if (openButton) {
        setGroup(openButton, false);
        openButton.focus();
      }
    });
  }

  // 1b4. Phone drawer: the category groups are <details> elements (and so are the lists inside them,
  //      which slide too but do not close each other). Opening one group closes the others,
  //      so only one group is expanded at a time, and each one slides open or shut. A <details>
  //      element cannot animate by itself, so the click is taken over: the element keeps its
  //      "open" attribute while its height is animated, and the attribute is removed at the end of
  //      a close. With reduced motion (or no Web Animations support) it just opens and closes.
  var drawerGroups = Array.prototype.slice.call(document.querySelectorAll(".drawer-group"));
  var motionQuery = window.matchMedia ? window.matchMedia("(prefers-reduced-motion: reduce)") : null;

  // Brings an opened row back into view when a longer list closing above it has pushed it under the header.
  function keepInView(summary) {
    if (summary && summary.scrollIntoView) summary.scrollIntoView({ block: "nearest" });
  }

  function slideGroup(group, open) {
    var summary = group.querySelector("summary");
    if (!summary || !group.animate || (motionQuery && motionQuery.matches)) {
      group.open = open;
      if (open) keepInView(summary);
      return;
    }
    var startHeight = group.offsetHeight;
    if (group._slide) {
      group._slide.onfinish = null;
      group._slide.oncancel = null;
      group._slide.cancel();
    }
    group.style.overflow = "hidden";
    group.classList.toggle("is-closing", !open);
    if (open) group.open = true;
    var endHeight = open ? group.offsetHeight : summary.offsetHeight;
    var slide = group.animate(
      { height: [startHeight + "px", endHeight + "px"] },
      { duration: 250, easing: "ease" }
    );
    group._slide = slide;
    function done() {
      group._slide = null;
      group.style.overflow = "";
      group.classList.remove("is-closing");
      if (!open) group.open = false;
      else keepInView(summary);
    }
    slide.onfinish = done;
    slide.oncancel = function () {
      group._slide = null;
      group.style.overflow = "";
    };
  }

  drawerGroups.forEach(function (group) {
    var summary = group.querySelector(".drawer-group-summary");
    if (!summary) return;
    summary.addEventListener("click", function (event) {
      event.preventDefault();
      var willOpen = !group.open || group.classList.contains("is-closing");
      if (willOpen) {
        drawerGroups.forEach(function (other) {
          if (other !== group && other.open) slideGroup(other, false);
        });
      }
      slideGroup(group, willOpen);
    });
  });

  // The lists inside a group (Web Coding, PDF Tools, Theory...) use the same slide.
  Array.prototype.forEach.call(document.querySelectorAll(".drawer-section"), function (section) {
    section.querySelector("summary").addEventListener("click", function (event) {
      event.preventDefault();
      slideGroup(section, !section.open || section.classList.contains("is-closing"));
    });
  });

  // Explore the Site card (right-hand menu): the same slide, and opening one group closes the others.
  var exploreGroups = Array.prototype.slice.call(document.querySelectorAll(".explore-group"));
  exploreGroups.forEach(function (group) {
    group.querySelector("summary").addEventListener("click", function (event) {
      event.preventDefault();
      var willOpen = !group.open || group.classList.contains("is-closing");
      if (willOpen) {
        exploreGroups.forEach(function (other) {
          if (other !== group && other.open) slideGroup(other, false);
        });
      }
      slideGroup(group, willOpen);
    });
  });

  // The closed "Explore the Site" row at the top of a right-hand column uses the same slide.
  Array.prototype.forEach.call(document.querySelectorAll(".explore-row"), function (row) {
    row.querySelector("summary").addEventListener("click", function (event) {
      event.preventDefault();
      slideGroup(row, !row.open || row.classList.contains("is-closing"));
    });
  });

  // Right-hand cards that scroll inside: start with the current page's row in the middle of the card, so it is in view.
  // Only the card moves, never the page. Cards that show their whole list are left alone.
  Array.prototype.forEach.call(document.querySelectorAll(".lesson-side > .unit-box, .lesson-side > .quick-links"), function (card) {
    var row = card.querySelector('[aria-current="page"], .unit-current');
    if (!row || card.scrollHeight <= card.clientHeight) return;
    var cardBox = card.getBoundingClientRect();
    var rowBox = row.getBoundingClientRect();
    if (rowBox.top >= cardBox.top && rowBox.bottom <= cardBox.bottom) return;
    card.scrollTop += rowBox.top - cardBox.top - (card.clientHeight - rowBox.height) / 2;
  });

  // "On this page" card (IGCSE lessons, desktop): marks the section being read, and keeps its row in view when the card scrolls.
  var onPage = document.querySelector(".onpage-box");
  if (onPage) {
    var pageLinks = Array.prototype.slice.call(onPage.querySelectorAll('a[href^="#"]'));
    var pageHeads = pageLinks.map(function (link) { return document.getElementById(link.getAttribute("href").slice(1)); });
    var readingLink = null, onPageWaiting = false, clickedLink = null, clickedAt = 0;
    var markSection = function () {
      onPageWaiting = false;
      if (!onPage.offsetParent) return;   // hidden on phones and tablets
      // The last heading above a line 40% of the way down the window is the section being read.
      var line = window.innerHeight * 0.4, now = null;
      pageHeads.forEach(function (head, i) { if (head && head.getBoundingClientRect().top <= line) now = pageLinks[i]; });
      // Just after a click, the clicked section is the one being read, even when it is so short that the next heading is close behind.
      if (clickedLink && Date.now() - clickedAt < 800) now = clickedLink;
      if (now === readingLink) return;
      if (readingLink) readingLink.removeAttribute("aria-current");
      if (now) now.setAttribute("aria-current", "location");
      readingLink = now;
      if (!now || onPage.scrollHeight <= onPage.clientHeight) return;
      var box = onPage.getBoundingClientRect(), row = now.getBoundingClientRect();
      if (row.top < box.top || row.bottom > box.bottom) onPage.scrollTop += row.top - box.top - (onPage.clientHeight - row.height) / 2;
    };
    var queueMark = function () { if (!onPageWaiting) { onPageWaiting = true; requestAnimationFrame(markSection); } };
    window.addEventListener("scroll", queueMark, { passive: true });
    window.addEventListener("resize", queueMark);
    pageLinks.forEach(function (link) {
      link.addEventListener("click", function () { clickedLink = link; clickedAt = Date.now(); queueMark(); });
    });
    markSection();
  }

  // 1c. Phone menu: the hamburger opens a panel that slides in from the left (the CSS does the
  //     sliding; this only toggles a class on <html>). Tablet and up use the category row instead.
  var menuBtn = document.getElementById("menuToggle");
  var drawer = document.getElementById("site-drawer");
  var drawerOverlay = document.getElementById("drawer-overlay");
  if (menuBtn && drawer && drawerOverlay) {
    var page = document.documentElement;

    var closingTimer = null;

    function setDrawer(open) {
      var wasOpen = page.classList.contains("drawer-open");
      // While the menu slides away (0.4s) the X turns back into bars; the CSS reads this class.
      clearTimeout(closingTimer);
      page.classList.remove("drawer-closing");
      if (!open && wasOpen) {
        page.classList.add("drawer-closing");
        closingTimer = setTimeout(function () { page.classList.remove("drawer-closing"); }, 450);
      }
      page.classList.toggle("drawer-open", open);
      menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
      menuBtn.setAttribute("aria-label", open ? "Close menu" : "Open menu");
      if (open) {
        menuBtn.focus();
      }
    }

    // The header button is the menu's close button too: it turns into an X while the menu is open.
    menuBtn.addEventListener("click", function () {
      setDrawer(!page.classList.contains("drawer-open"));
    });
    drawerOverlay.addEventListener("click", function () {
      setDrawer(false);
      menuBtn.focus();
    });

    document.addEventListener("keydown", function (event) {
      if (!page.classList.contains("drawer-open")) return;
      if (event.key === "Escape") {
        setDrawer(false);
        menuBtn.focus();
      } else if (event.key === "Tab") {
        // Keep keyboard focus inside the open menu.
        var items = drawer.querySelectorAll("a[href], button, input");
        var first = items[0];
        var last = items[items.length - 1];
        if (event.shiftKey && document.activeElement === first) {
          event.preventDefault();
          last.focus();
        } else if (!event.shiftKey && document.activeElement === last) {
          event.preventDefault();
          first.focus();
        }
      }
    });

    // If the window grows to tablet size with the menu open, close it. (Same test as the "phone"
    // media query in styles.css: narrow, or sideways and short.)
    var phoneQuery = window.matchMedia("(max-width: 767.98px), (max-width: 1000px) and (max-height: 500px)");
    window.addEventListener("resize", function () {
      if (!phoneQuery.matches && page.classList.contains("drawer-open")) setDrawer(false);
    });
  }

  // 2. Search: filter guide cards as the visitor types.
  var input = document.getElementById("search");
  if (input) {
    var cards = document.querySelectorAll("[data-search]");
    var noResults = document.getElementById("no-results");

    input.addEventListener("input", function () {
      var terms = input.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
      var shown = 0;

      cards.forEach(function (card) {
        var text = card.getAttribute("data-search");
        var match = terms.every(function (term) {
          return text.indexOf(term) !== -1;
        });
        card.hidden = !match;
        if (match) shown++;
      });

      if (noResults) noResults.hidden = shown !== 0;
      if (window.FixwiseSearch) window.FixwiseSearch.log(input.value, shown);
    });
  }
})();

// 2b. Enlarge a guide picture. Tapping (or clicking, or pressing Enter on) a diagram or photo in a guide opens it in a
//     full-screen viewer. On a phone the picture fits the screen (v296); pinch to zoom in to read small text in a diagram.
//     Tap the picture area, press Escape or use the Close button to go back.
(function () {
  var pictures = document.querySelectorAll(".step-figure img, .hero-figure img, .lesson-figure img, .unit-hero img, .pc-section-pic img, .bc-section-pic img");
  // Unit overview pages: the "View the syllabus extract" link opens its image in the same viewer (the plain link still works without JavaScript).
  var extracts = document.querySelectorAll("a.syl-extract");
  if (!pictures.length && !extracts.length) return;

  var viewer = document.createElement("div");
  viewer.className = "image-viewer";
  viewer.hidden = true;
  viewer.setAttribute("role", "dialog");
  viewer.setAttribute("aria-modal", "true");
  viewer.setAttribute("aria-label", "Enlarged picture");

  var closeBtn = document.createElement("button");
  closeBtn.type = "button";
  closeBtn.className = "image-viewer-close";
  closeBtn.textContent = "Close";

  var scroller = document.createElement("div");
  scroller.className = "image-viewer-scroll";
  var big = document.createElement("img");
  big.className = "image-viewer-img";
  scroller.appendChild(big);

  var hint = document.createElement("p");
  hint.className = "image-viewer-hint";
  hint.textContent = "Pinch to zoom";

  viewer.appendChild(closeBtn);
  viewer.appendChild(hint);
  viewer.appendChild(scroller);
  document.body.appendChild(viewer);

  var opener = null;
  var openAttempt = 0;

  function open(img) {
    opener = img;
    viewer.classList.toggle("viewer-section", !!img.closest(".pc-section-pic, .bc-section-pic")); // small SVGs: enlarge past their own 480px
    viewer.classList.toggle("viewer-tall", img.tagName === "A"); // syllabus extracts are tall pages: fit the width and scroll down
    big.src = img.currentSrc || img.src || img.href;
    big.alt = img.alt || img.getAttribute("data-alt") || "";
    // Show the viewer only when the picture is decoded, so the zoom and the background fade start together
    // (otherwise the box can appear first and the picture pops in later). If decoding fails, show it anyway.
    var attempt = ++openAttempt;
    var show = function () {
      if (attempt !== openAttempt || !viewer.hidden) return;
      viewer.hidden = false;
      document.documentElement.classList.add("viewer-open");
      scroller.scrollLeft = 0;
      scroller.scrollTop = 0;
      closeBtn.focus();
    };
    if (big.decode) big.decode().then(show, show); else show();
  }

  function close() {
    openAttempt++; // cancels a picture that is still decoding
    if (viewer.hidden) return;
    viewer.hidden = true;
    document.documentElement.classList.remove("viewer-open");
    big.removeAttribute("src");
    resetPageZoom();
    if (opener) opener.focus();
  }

  // If the visitor pinched the enlarged picture, the browser zoomed the whole page. Closing the viewer
  // resets that zoom: the viewport tag is briefly set to maximum-scale=1 and then restored (best effort;
  // browsers that ignore this change keep their zoom until the visitor pinches back).
  function resetPageZoom() {
    var meta = document.querySelector('meta[name="viewport"]');
    if (!meta || !window.visualViewport || window.visualViewport.scale <= 1) return;
    var original = meta.getAttribute("content");
    meta.setAttribute("content", "width=device-width, initial-scale=1, maximum-scale=1");
    setTimeout(function () { meta.setAttribute("content", original); }, 100);
  }

  Array.prototype.forEach.call(pictures, function (img) {
    img.tabIndex = 0;
    img.setAttribute("role", "button");
    img.setAttribute("aria-label", (img.alt ? img.alt + " " : "") + "(press to enlarge)");
    img.addEventListener("click", function () { open(img); });
    img.addEventListener("keydown", function (event) {
      if (event.key === "Enter" || event.key === " ") {
        event.preventDefault();
        open(img);
      }
    });
  });

  Array.prototype.forEach.call(extracts, function (link) {
    link.addEventListener("click", function (event) {
      event.preventDefault();
      open(link);
    });
  });

  closeBtn.addEventListener("click", close);
  // A tap on the dark area around the picture also closes it (a tap on the picture itself does not, so scrolling is safe).
  viewer.addEventListener("click", function (event) {
    if (event.target === viewer || event.target === scroller) close();
  });
  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape") close();
    // Keep keyboard focus on the Close button while the viewer is open.
    if (event.key === "Tab" && !viewer.hidden) {
      event.preventDefault();
      closeBtn.focus();
    }
  });
})();

// 3. Ads: Google AdSense slots. Stays off until enabled is set to true.
(function () {
  var ADS = {
    enabled: false, // change to true once AdSense has approved the site
    preview: false, // true shows grey placeholder boxes to check the layout; loads nothing from Google
    client: "ca-pub-XXXXXXXXXXXXXXXX", // your AdSense publisher ID
    slots: {
      top: "1111111111",    // ad unit ID for the slot under the intro
      bottom: "2222222222", // ad unit ID for the slot at the end of the page
      middle: "3333333333"  // ad unit ID for the slot halfway through long guides
    },
    middleMinSteps: 6 // guides with fewer steps than this get no mid-guide ad
  };

  if (!ADS.enabled && !ADS.preview) return;

  var main = document.getElementById("main");
  if (!main) return;

  // Ads only appear on the home page, category pages (.intro) and guide pages (.guide),
  // never on About, Contact, Privacy, Terms, Licence or the site map.
  var intro = main.querySelector(".intro");
  var guide = main.querySelector(".guide");
  if (!intro && !guide) return;

  // Load the AdSense library once. Preview mode loads nothing from Google.
  if (!ADS.preview) {
    var script = document.createElement("script");
    script.async = true;
    script.src = "https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=" + ADS.client;
    document.head.appendChild(script);
  }

  // Build one ad container. Ad containers get a fixed minimum height so the page does not jump.
  function makeSlot(slotId) {
    var wrap = document.createElement("div");
    wrap.className = "ad-slot";
    wrap.setAttribute("aria-label", "Advertisement");
    wrap.style.cssText = "margin:1.5rem auto;max-width:728px;min-height:100px;text-align:center;";

    // A visible label, so visitors can tell the ad from the guide content.
    var label = document.createElement("p");
    label.className = "ad-label";
    label.textContent = "Advertisement";
    wrap.appendChild(label);

    if (ADS.preview) {
      var box = document.createElement("div");
      box.className = "ad-placeholder";
      box.textContent = "Ad space";
      wrap.appendChild(box);
      return wrap;
    }

    var ins = document.createElement("ins");
    ins.className = "adsbygoogle";
    ins.style.display = "block";
    ins.setAttribute("data-ad-client", ADS.client);
    ins.setAttribute("data-ad-slot", slotId);
    ins.setAttribute("data-ad-format", "auto");
    ins.setAttribute("data-full-width-responsive", "true");

    wrap.appendChild(ins);
    return wrap;
  }

  // Top slot: only on the home and category pages, straight after the intro.
  // Guide pages get no top ad, so the title and any safety warning come first.
  if (intro) {
    intro.insertAdjacentElement("afterend", makeSlot(ADS.slots.top));
  }

  // Bottom slot: end of the main content. On a guide page it goes after the steps
  // and before "More in ..." so it is not mixed in with the guide cards.
  var bottomSlot = makeSlot(ADS.slots.bottom);
  var related = main.querySelector(".related");
  if (related) {
    related.insertAdjacentElement("beforebegin", bottomSlot);
  } else {
    main.appendChild(bottomSlot);
  }

  // Middle slot: only on guides with at least ADS.middleMinSteps steps. The step list is split
  // in two at the halfway point and the ad goes between the halves. The second half keeps
  // counting from where the first stopped, so the step numbers stay continuous.
  var steps = main.querySelector("ol.steps");
  if (guide && steps && steps.children.length >= ADS.middleMinSteps) {
    var items = Array.prototype.slice.call(steps.children);
    var splitAt = Math.ceil(items.length / 2);
    var secondHalf = document.createElement("ol");
    secondHalf.className = steps.className;
    secondHalf.start = splitAt + 1; // correct numbering for screen readers
    secondHalf.style.counterReset = "step " + splitAt; // correct numbering on screen
    items.slice(splitAt).forEach(function (li) { secondHalf.appendChild(li); });
    var middleSlot = makeSlot(ADS.slots.middle);
    steps.insertAdjacentElement("afterend", middleSlot);
    middleSlot.insertAdjacentElement("afterend", secondHalf);
  }

  // Ask AdSense to fill each container (not in preview mode).
  if (!ADS.preview) {
    document.querySelectorAll(".adsbygoogle").forEach(function () {
      (window.adsbygoogle = window.adsbygoogle || []).push({});
    });
  }
})();

// Print button on guide pages: opens the browser's print window. The print styles in the CSS do the rest.
(function () {
  document.addEventListener("click", function (event) {
    if (event.target.closest && event.target.closest(".print-btn")) {
      window.print();
    }
  });
})();

// v200: collapsible unit cards on course pages. The card head is a button; its lesson list slides
// open or shut with the same height animation as the phone menu groups. The + sign turns into a minus
// in CSS (aria-expanded drives it). With reduced motion, or no Web Animations support, it just shows or hides.
(function () {
  var cards = Array.prototype.slice.call(document.querySelectorAll(".card-unit"));
  if (!cards.length) return;
  var motionQuery = window.matchMedia ? window.matchMedia("(prefers-reduced-motion: reduce)") : null;

  function setUnit(card, open) {
    var button = card.querySelector(".card-toggle");
    var panel = card.querySelector(".unit-panel");
    if (!button || !panel) return;
    // Only one unit open at a time (Mark, 19 Dec 2026): opening a unit closes any other open unit.
    if (open) {
      cards.forEach(function (other) {
        var otherButton = other.querySelector(".card-toggle");
        if (other !== card && otherButton && otherButton.getAttribute("aria-expanded") === "true") setUnit(other, false);
      });
    }
    // Stop any slide already running, so a quick second click reverses it from where it is.
    if (card._slide) {
      card._slide.onfinish = null;
      card._slide.oncancel = null;
      card._slide.cancel();
      card._slide = null;
    }
    button.setAttribute("aria-expanded", open ? "true" : "false");
    if (!panel.animate || (motionQuery && motionQuery.matches)) {
      card.classList.toggle("is-open", open);
      return;
    }
    var startHeight = panel.offsetHeight;
    if (open) card.classList.add("is-open"); // shows the panel so its full height can be measured
    var endHeight = open ? panel.scrollHeight : 0;
    panel.style.overflow = "hidden";
    var slide = panel.animate(
      { height: [startHeight + "px", endHeight + "px"] },
      { duration: 250, easing: "ease" }
    );
    card._slide = slide;
    slide.onfinish = function () {
      card._slide = null;
      panel.style.overflow = "";
      if (!open) card.classList.remove("is-open"); // hide the panel only once it has closed
    };
    slide.oncancel = function () {
      card._slide = null;
      panel.style.overflow = "";
    };
  }

  cards.forEach(function (card) {
    var button = card.querySelector(".card-toggle");
    if (!button) return;
    button.addEventListener("click", function () {
      setUnit(card, button.getAttribute("aria-expanded") !== "true");
    });
  });

  // Course landing pages: a unit link in the right-hand menu (or a #unit address) opens that unit's card.
  function openFromHash() {
    var id = decodeURIComponent(window.location.hash.slice(1));
    var card = id && document.getElementById(id);
    if (card && card.classList.contains("card-unit") && !card.classList.contains("is-open")) setUnit(card, true);
  }
  window.addEventListener("hashchange", openFromHash);
  openFromHash();
})();

/* iPhone and iPad only show a link's pressed style (:active) when the page listens for touches. This empty listener switches it on,
   so the Previous and Next buttons fill with colour as soon as they are pressed. */
document.addEventListener("touchstart", function () {}, { passive: true });

/* Stop copying and pasting site content (applies to every page).
   Copy, cut, paste and the right-click menu are blocked everywhere except
   form fields and the search boxes, so visitors can still type and search. */
(function () {
  function isFormField(target) {
    if (!target || !target.closest) return false;
    return !!target.closest("input, textarea, select, [contenteditable='true']");
  }

  ["copy", "cut", "paste", "contextmenu"].forEach(function (type) {
    document.addEventListener(type, function (event) {
      if (!isFormField(event.target)) {
        event.preventDefault(); // stops the browser's copy, cut, paste and right-click menu
      }
    });
  });

  // Block dragging page content out of the page (images and any selected text).
  document.addEventListener("dragstart", function (event) {
    if (!isFormField(event.target)) event.preventDefault();
  });

  // Ctrl+C / Ctrl+X (or Cmd on Mac) on page text, as a backup to the CSS selection block.
  document.addEventListener("keydown", function (event) {
    var key = (event.key || "").toLowerCase();
    var mod = event.ctrlKey || event.metaKey;
    if (!mod || isFormField(event.target)) return;
    if (key === "c" || key === "x") {
      event.preventDefault();
    }
  });
})();

// "Show more" for long "In this unit" lists (desktop only; css v303). Shows or hides the lessons past the first half.
document.addEventListener("click", function (event) {
  var btn = event.target && event.target.closest ? event.target.closest(".unit-more-btn") : null;
  if (!btn) return;
  var box = btn.parentNode;
  var open = !box.classList.contains("is-open");
  box.classList.toggle("is-open", open);
  btn.setAttribute("aria-expanded", open ? "true" : "false");
  btn.textContent = open ? btn.getAttribute("data-less") : btn.getAttribute("data-more");
});

// 3. Open at a searched word. A search result links to a page as page.html?find=word, and usually names the
//    section to open at too: &sec=heading (&n=2 when several headings share that text, &parent=h2 for an h3).
//    The words are highlighted in the page text and the page scrolls to the best one inside that section. The
//    summary, key words, title and breadcrumb at the top are skipped, because the word would always be found
//    there first.
(function () {
  var params = new URLSearchParams(window.location.search);
  var find = params.get("find");
  var main = document.getElementById("main");
  if (!find || !main) return;
  var atTop = params.get("top") === "1";   // the page's title matched: highlight the words, stay at the top
  // The section the search chose: its heading and the heading that ends it (the next one of the same or a higher
  // level). Only visible headings outside the side menus count, so phone and desktop copies are not counted twice.
  function norm(t) { return (t || "").toLowerCase().replace(/[^a-z0-9]+/g, " ").trim(); }
  var section = null, sectionEnd = null;
  var sec = params.get("sec");
  if (sec) {
    var heads = Array.prototype.slice.call(main.querySelectorAll("h2, h3")).filter(function (h) {
      return !h.closest(".lesson-side, .pager, .unit-back") && h.getClientRects().length > 0;
    });
    var want = norm(sec), parent = norm(params.get("parent")), nth = parseInt(params.get("n") || "0", 10) || 0;
    var inParent = !parent, matches = [];
    heads.forEach(function (h) {
      if (parent && h.tagName === "H2") inParent = norm(h.textContent) === parent;
      if (norm(h.textContent) === want && (inParent || !parent)) matches.push(h);
    });
    // With a parent, the first matching h3 under that h2 is the one; otherwise the nth heading with that text.
    section = parent ? matches[0] : matches[Math.min(nth, matches.length - 1)];
    if (section) {
      var level = section.tagName === "H2" ? 2 : 3;
      for (var i = heads.indexOf(section) + 1; i < heads.length; i++) {
        if ((heads[i].tagName === "H2" ? 2 : 3) <= level) { sectionEnd = heads[i]; break; }
      }
    }
  }
  function inSection(node) {
    if (!section) return true;
    if (section === node || section.contains(node)) return true;
    var after = section.compareDocumentPosition(node) & Node.DOCUMENT_POSITION_FOLLOWING;
    var before = !sectionEnd || (sectionEnd.compareDocumentPosition(node) & Node.DOCUMENT_POSITION_PRECEDING);
    return !!(after && before);
  }
  var words = (find.toLowerCase().match(/[a-z0-9]+/g) || []).filter(function (w) { return w.length >= 2; });
  if (!words.length) return;
  // Several words: highlight them as a phrase when the page has that phrase, otherwise each word on its own.
  // A plural ending counts as part of a word.
  var pattern = new RegExp("\\b(?:" + words.join("|") + ")(?:e?s)?\\b", "gi");
  if (words.length > 1) {
    var phrase = new RegExp("\\b" + words.join("\\s+") + "(?:e?s)?\\b", "gi");
    if (phrase.test(main.textContent)) pattern = new RegExp(phrase.source, "gi");
  }
  var skip = "script, style, h1, .breadcrumb, .lead, .keywords, .unit-back, .lesson-side, .pager, mark";
  var walker = document.createTreeWalker(main, NodeFilter.SHOW_TEXT, {
    acceptNode: function (node) {
      if (!node.nodeValue.trim() || !node.parentElement || node.parentElement.closest(skip)) return NodeFilter.FILTER_REJECT;
      return NodeFilter.FILTER_ACCEPT;
    }
  });
  var nodes = [];
  while (walker.nextNode()) nodes.push(walker.currentNode);
  var first = null;
  nodes.forEach(function (node) {
    var text = node.nodeValue;
    pattern.lastIndex = 0;
    var match, last = 0, frag = null;
    while ((match = pattern.exec(text)) !== null) {
      frag = frag || document.createDocumentFragment();
      if (match.index > last) frag.appendChild(document.createTextNode(text.slice(last, match.index)));
      var mark = document.createElement("mark");
      mark.className = "find-hit";
      mark.textContent = match[0];
      frag.appendChild(mark);
      if (!first) first = mark;
      last = match.index + match[0].length;
    }
    if (frag) {
      if (last < text.length) frag.appendChild(document.createTextNode(text.slice(last)));
      node.parentNode.replaceChild(frag, node);
    }
  });
  // Remove ?find= from the address bar once the search has been applied. Otherwise a refresh (on a phone
  // especially) reloads the same address and jumps back to the keyword instead of the top of the page.
  // The address keeps any #section part. Browsers without history.replaceState skip this.
  if (window.history && window.history.replaceState) {
    window.history.replaceState(window.history.state, "", window.location.pathname + window.location.hash);
  }
  if ((first || section) && !atTop) {
    // Go to the most meaningful match, not just the first one. A heading beats a paragraph, a paragraph beats a
    // table cell, and a bullet or a picture caption comes last, so "encryption" opens at the Encryption section
    // and not at a one-word bullet near the top. Matches in a bold term count a little extra. Ties go to the
    // earliest on the page.
    // Only matches that are shown can be scrolled to. Pictures and captions have a phone copy and a desktop copy,
    // and one of them is hidden, so matches inside hidden copies are left out (all of them are used if none is shown).
    var allMarks = Array.prototype.slice.call(main.querySelectorAll("mark.find-hit"));
    var marks = allMarks.filter(function (m) { return m.getClientRects().length > 0; });
    if (!marks.length) marks = allMarks;
    // Inside the chosen section only, when the search named one and the words are there.
    var inside = marks.filter(inSection);
    if (inside.length) marks = inside;
    var best = first, bestScore = -1;
    marks.forEach(function (mark) {
      var score = 20;
      var block;
      if (mark.closest("h2, h3, h4, h5, h6")) {
        score = 100;
      } else if (mark.closest("figcaption")) {
        score = 3;
      } else if (mark.closest(".lesson-objectives")) {
        score = 4;
      } else if ((block = mark.closest("li"))) {
        score = block.textContent.length < 60 ? 8 : 14;
      } else if (mark.closest("td, th")) {
        score = 10;
      } else if ((block = mark.closest("p"))) {
        score = 40 + Math.min(block.querySelectorAll("mark.find-hit").length, 5) * 3;
      }
      if (mark.closest("strong, b")) score += 10;
      if (score > bestScore) { bestScore = score; best = mark; }
    });
    // A heading is shown at the top of the screen, just under the fixed header, so its section starts there.
    // Anything else is centred.
    var heading = best.closest("h2, h3, h4, h5, h6");
    // When the search named a section, the page always opens at that section's heading (the result shows that
    // heading, so it is what the visitor expects to see first). The words below it are highlighted.
    if (section) heading = section;
    if (section && !inside.length) best = section;
    // The h2 above an h3, so an h3 can open with the heading of its part of the page in view.
    var parentH2 = null;
    if (heading && heading.tagName === "H3") {
      var all = Array.prototype.slice.call(main.querySelectorAll("h2, h3")).filter(function (h) {
        return !h.closest(".lesson-side, .pager, .unit-back") && h.getClientRects().length > 0;
      });
      for (var k = all.indexOf(heading) - 1; k >= 0; k--) { if (all[k].tagName === "H2") { parentH2 = all[k]; break; } }
    }
    // Where to put the top of the screen: the heading, or its h2 when that is less than half a screen above it
    // (so the h1 > h2 > h3 order stays clear). A match in plain text is centred instead.
    var GAP_TOP = 90;
    function anchor() {
      if (!heading) return null;
      if (parentH2 && heading.getBoundingClientRect().top - parentH2.getBoundingClientRect().top < window.innerHeight * 0.45) {
        return parentH2;
      }
      return heading;
    }
    // Glide to the match (smooth), or jump at once for visitors who prefer reduced motion. A later scroll that
    // corrects the position (see below) simply retargets the glide.
    function go() {
      var a = anchor();
      var reduce = !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);
      var behavior = reduce ? "instant" : "smooth";
      if (a) {
        window.scrollTo({ top: window.scrollY + a.getBoundingClientRect().top - GAP_TOP, behavior: behavior });
      } else {
        var r = best.getBoundingClientRect();
        window.scrollTo({ top: window.scrollY + r.top - (window.innerHeight - r.height) / 2, behavior: behavior });
      }
    }
    // Wait a moment so images above have their space.
    // Pictures above the match load after the page has started, and each one moves the match down the page.
    // So go again whenever the page changes size, until 6 seconds after the page has loaded, and stop as soon as the
    // visitor scrolls or taps.
    var userMoved = false;
    var stopAt = Date.now() + 15000;
    window.addEventListener("load", function () { stopAt = Date.now() + 6000; });
    ["wheel", "touchstart", "keydown", "mousedown"].forEach(function (ev) {
      window.addEventListener(ev, function () { userMoved = true; }, { passive: true, once: true });
    });
    // Repeated scrolls restart the smooth scrolling and look jerky, so wait until pictures stop loading
    // (250 ms quiet) and only scroll again if the match has drifted more than 60 px from where it should be.
    var timer = null;
    function drifted() {
      var a = anchor();
      var r = (a || best).getBoundingClientRect();
      var want = a ? GAP_TOP : (window.innerHeight - r.height) / 2;
      return Math.abs(r.top - want) > 30;
    }
    function realign() {
      clearTimeout(timer);
      timer = setTimeout(function () { if (!userMoved && Date.now() < stopAt && drifted()) go(); }, 250);
    }
    document.addEventListener("load", realign, true);   // load events of pictures do not bubble, so use capture
    if (window.ResizeObserver) new ResizeObserver(realign).observe(main);   // anything else that changes the layout
    window.addEventListener("load", go);
    window.addEventListener("load", realign);
    go();   // straight away, then again as the page settles
  }
})();

// 4. Lesson header. (a) Under 1024px, a summary longer than 3 lines is cut to 3 lines with a + button at the right
//    edge under it. At 1024px and up the full summary shows and there is no button. (b) The key words box is a <details>: open when its list fits in 3 lines, closed when it is longer.
//    The line count is measured on the real screen, so it follows the screen width. Without this script the
//    summary shows in full and the key words box starts closed.
(function () {
  var head = document.querySelector(".lesson-head");
  if (!head) return;

  var lead = head.querySelector(".lead:not(.no-clamp)");   // .no-clamp: the Tech News pages show the full summary
  if (lead) {
    var expanded = false;
    var button = document.createElement("button");
    button.type = "button";
    button.className = "clamp-toggle";
    button.hidden = true;
    button.setAttribute("aria-label", "Show more");
    button.setAttribute("aria-expanded", "false");
    lead.parentNode.insertBefore(button, lead.nextSibling);
    var wideScreen = window.matchMedia("(min-width: 1024px)");
    var updateLead = function () {
      lead.classList.remove("is-clamped");
      if (wideScreen.matches) {   // desktop: full summary, no + button
        button.hidden = true;
        lead.classList.remove("has-toggle");
        return;
      }
      var lineHeight = parseFloat(window.getComputedStyle(lead).lineHeight) || 24;
      var tooLong = Math.round(lead.getBoundingClientRect().height / lineHeight) > 3;
      button.hidden = !tooLong;
      lead.classList.toggle("has-toggle", tooLong);
      if (tooLong && !expanded) {
        lead.style.setProperty("--clamp-lines", 3);
        lead.classList.add("is-clamped");
      }
    };
    button.addEventListener("click", function () {
      expanded = !expanded;
      button.setAttribute("aria-label", expanded ? "Show less" : "Show more");
      button.setAttribute("aria-expanded", expanded ? "true" : "false");
      updateLead();
    });
    updateLead();
    window.addEventListener("load", updateLead);
    window.addEventListener("resize", updateLead);
  }

  // 1c. Wide tables: scroll arrows. Each .table-wrap goes inside a .table-frame with two grey arrows.
  //     The arrows only show when the table is wider than its box. One press scrolls 80% of the visible
  //     width, so the last column on screen stays partly visible. Swiping still works (native scroll).
  var reduceMotion = !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);
  var ARROW_PATHS = { prev: "M15 6l-6 6 6 6", next: "M9 6l6 6-6 6" };
  var SCROLL_SHARE = 0.8;

  function makeArrow(kind, label, wrap) {
    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "table-scroll-btn table-scroll-btn--" + kind;
    btn.setAttribute("aria-label", label);
    btn.setAttribute("aria-disabled", "true");
    btn.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="' + ARROW_PATHS[kind] + '"/></svg>';
    btn.addEventListener("click", function () {
      if (btn.getAttribute("aria-disabled") === "true") return; // already at this end
      var step = Math.round(wrap.clientWidth * SCROLL_SHARE) * (kind === "prev" ? -1 : 1);
      if (wrap.scrollBy) {
        wrap.scrollBy({ left: step, behavior: reduceMotion ? "auto" : "smooth" });
      } else {
        wrap.scrollLeft += step; // very old browsers: jump instead of animate
      }
    });
    return btn;
  }

  document.querySelectorAll(".table-wrap").forEach(function (wrap) {
    var frame = document.createElement("div");
    frame.className = "table-frame";
    wrap.parentNode.insertBefore(frame, wrap);
    frame.appendChild(wrap);

    var prev = makeArrow("prev", "Scroll table left", wrap);
    var next = makeArrow("next", "Scroll table right", wrap);
    frame.appendChild(prev);
    frame.appendChild(next);

    // Shows or hides the arrows, and dims an arrow when the table is already at that end.
    var update = function () {
      var maxLeft = wrap.scrollWidth - wrap.clientWidth;
      var overflow = maxLeft > 2;
      var canPrev = overflow && wrap.scrollLeft > 2;
      var canNext = overflow && wrap.scrollLeft < maxLeft - 2;
      frame.classList.toggle("has-overflow", overflow);
      prev.setAttribute("aria-disabled", canPrev ? "false" : "true");
      next.setAttribute("aria-disabled", canNext ? "false" : "true");
    };
    wrap.addEventListener("scroll", update, { passive: true });
    // Hide the arrows while the table is moving (swipe or arrow press). They return 700ms after movement stops.
    var moveTimer = null;
    wrap.addEventListener("scroll", function () {
      frame.classList.add("is-moving");
      clearTimeout(moveTimer);
      moveTimer = setTimeout(function () { frame.classList.remove("is-moving"); }, 700);
    }, { passive: true });
    window.addEventListener("resize", update);
    if ("ResizeObserver" in window) new ResizeObserver(update).observe(wrap);
    update();
  });
})();


// Course landing pages: all unit cards are the same size. Long unit titles wrap onto 2-5 lines, so the tallest closed card
// is measured (with the minimum height cleared) and its height is set as --unit-card-h on the page card; the CSS uses it as
// every card's minimum height. Open cards are skipped when measuring, because their lesson list makes them taller on purpose.
(function () {
  var page = document.querySelector(".course-card--tiles");
  if (!page) return;
  var cards = page.querySelectorAll(".card-unit, .card-static, .card-link");
  if (!cards.length) return;
  var queued = false;
  function equalise() {
    queued = false;
    page.style.removeProperty("--unit-card-h");
    var tallest = 0;
    Array.prototype.forEach.call(cards, function (card) {
      var box = card.classList.contains("is-open") ? card.querySelector(".card-toggle") : card;
      if (!box) return;
      var h = box.getBoundingClientRect().height + (box === card ? 0 : 2);   // +2 = the card's border, when only the button is measured
      if (h > tallest) tallest = h;
    });
    if (tallest) page.style.setProperty("--unit-card-h", Math.ceil(tallest) + "px");
  }
  function queue() { if (!queued) { queued = true; window.requestAnimationFrame(equalise); } }
  equalise();
  window.addEventListener("resize", queue);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(queue);
})();


// Landing pages: "Show more" under a grid of story cards. CSS decides how many show while the grid is closed
// (12, or 6 on phones). Without JavaScript the button stays hidden and every card shows.
document.querySelectorAll(".lx-more-btn").forEach(function (button) {
  var grid = button.previousElementSibling;
  grid.classList.add("stories--fold");
  button.hidden = false;
  button.addEventListener("click", function () {
    var open = grid.classList.toggle("is-open");
    button.setAttribute("aria-expanded", open);
    button.textContent = open ? button.dataset.less : button.dataset.more;
    if (!open) button.scrollIntoView({ block: "nearest" });
  });
});

// Puts the blocks of each part on A4 pages. A step is one block, so its words and its picture are always on the same page.
// A heading (and the sentence under it) goes to the next page with the block that follows it.
(async function () {
  await document.fonts.ready;
  await Promise.all([...document.images].map(i => i.decode().catch(() => {})));
  window.problems = [];
  const flow = document.getElementById("flow"), mark = document.getElementById("mark").innerHTML;
  let number = 2;
  [...flow.children].forEach(function (part, k) {
    let body, first = true;
    function page() {
      number += 1;
      const p = document.createElement("div");
      p.className = "page"; p.style.cssText = part.style.cssText;
      if (first) { p.id = "s" + k; document.querySelector(`[data-for="${k}"]`).textContent = number; first = false; }
      p.innerHTML = `<div class="head">${TITLE}</div><div class="mark" aria-hidden="true">${mark}</div><div class="body"></div><div class="end-line"><span></span><b>${number}</b></div>` + (part.dataset.tab ? `<div class="tab" aria-hidden="true">${part.dataset.tab}</div>` : "");
      p.querySelector(".end-line span").textContent = part.dataset.name;
      document.body.insertBefore(p, flow);
      body = p.querySelector(".body");
    }
    page();
    [...part.children].forEach(function (b, i, all) {
      body.append(b);
      if (body.scrollHeight <= body.clientHeight + 1) { return; }
      if (b.matches(".end")) {           // the last picture can be a little smaller, so it does not need a page of its own
        const img = b.querySelector("img"), own = img.style.width;
        for (let w = parseFloat(own) || 100; w >= 60; w -= 4) { img.style.width = w + "mm"; if (body.scrollHeight <= body.clientHeight + 1) { return; } }
        img.style.width = own;
      }
      if (b.matches(".play") && all[i - 1].matches(".end")) {     // guide 2: the challenge comes after the last picture
        const img = all[i - 1].querySelector("img");
        for (let w = 100; w >= 48; w -= 4) { img.style.width = w + "mm"; if (body.scrollHeight <= body.clientHeight + 1) { return; } }
        img.style.width = "";
      }
      const move = [b];
      while (body.children.length > 1 && move[0].previousElementSibling && (move[0].previousElementSibling.matches("h3") || (!move[0].matches("h3") && move[0].previousElementSibling.matches("p.b") && move[0].previousElementSibling.previousElementSibling && move[0].previousElementSibling.previousElementSibling.matches("h3")))) { move.unshift(move[0].previousElementSibling); }
      page();
      move.forEach(m => body.append(m));
      if (body.scrollHeight > body.clientHeight + 1) { window.problems.push(part.dataset.name + ": too tall: " + b.textContent.slice(0, 50)); }
    });
  });
  flow.remove();
  window.done = true;
}());

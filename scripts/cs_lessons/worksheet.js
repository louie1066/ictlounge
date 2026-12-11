// Build a worksheet and an answer key (.docx) from a lesson's activity JSON.
// Usage: node worksheet.js data.json outdir basename
const fs = require("fs");
const d = require("docx");
const [, , dataFile, outDir, base] = process.argv;
const data = JSON.parse(fs.readFileSync(dataFile, "utf8"));
const FONT = "Arial";
const W = 9638; // A4 text width in DXA with 2 cm margins
const border = { style: d.BorderStyle.SINGLE, size: 6, color: "7F8C9A" };
const borders = { top: border, bottom: border, left: border, right: border };

const p = (text, opts = {}) => new d.Paragraph({ spacing: { after: 100 }, ...opts,
  children: [].concat(text).map(t => typeof t === "string" ? new d.TextRun(t) : t) });
const bold = t => new d.TextRun({ text: t, bold: true });
const mono = t => new d.TextRun({ text: t, font: "Consolas", bold: true });
const line = () => p("Answer: ______________________________________________", { spacing: { before: 120, after: 160 } });

function grid(bits, base = 2) {
  const heads = Array.from({ length: bits }, (_, i) => String(base ** (bits - 1 - i)));
  const cw = Math.floor(W / bits), widths = heads.map(() => cw), tw = cw * bits;
  const cell = (t, shade) => new d.TableCell({ borders, width: { size: cw, type: d.WidthType.DXA },
    shading: shade ? { fill: "DBEAFE", type: d.ShadingType.CLEAR } : undefined,
    margins: { top: 40, bottom: 40, left: 20, right: 20 },
    children: [new d.Paragraph({ alignment: d.AlignmentType.CENTER,
      children: [new d.TextRun({ text: t, bold: shade, size: bits > 8 ? 14 : 20 })] })] });
  return new d.Table({ width: { size: tw, type: d.WidthType.DXA }, columnWidths: widths, rows: [
    new d.TableRow({ children: heads.map(h => cell(h, true)) }),
    new d.TableRow({ height: { value: 420, rule: d.HeightRule.ATLEAST }, children: heads.map(() => cell("", false)) })] });
}

function build(key) {
  const kids = [
    new d.Paragraph({ heading: d.HeadingLevel.TITLE, children: [new d.TextRun(`${data.title}${key ? ": Answer Key" : ": Worksheet"}`)] }),
    p(`IGCSE Computer Science 0478 · ${data.unit}`),
  ];
  if (!key) kids.push(p("Name: ______________________________     Class: ____________     Date: ____________", { spacing: { before: 120, after: 200 } }));
  else kids.push(p("Each answer is followed by the working or the reason.", { spacing: { after: 200 } }));
  data.activities.forEach(act => {
    kids.push(new d.Paragraph({ heading: d.HeadingLevel.HEADING_1, children: [new d.TextRun(act.title)] }));
    kids.push(p(act.intro.replace("Choose an answer or type it in the box.", "Circle or write your answer.").replace("Type the denary number in the box.", "Write the denary number on the answer line.")));
    act.items.forEach((it, n) => {
      const letter = String.fromCharCode(97 + n) + ") ";
      const ask = [bold(letter + it.ask + (it.code ? " " : ""))];
      if (it.code) ask.push(mono(it.code));
      kids.push(p(ask, { keepNext: true, spacing: { before: 160, after: 80 } }));
      if (it.kind === "choice") {
        const opts = it.yesno ? [["yes", "Yes"], ["no", "No"]] : it.options;
        opts.forEach(([v, t]) => {
          const right = key && v === it.answer;
          kids.push(p([new d.TextRun({ text: (right ? "☑  " : "☐  ") + t, bold: right })], { indent: { left: 400 }, spacing: { after: 40 } }));
        });
      } else if (!key) {
        if (it.kind === "binary") { kids.push(grid(it.bits)); kids.push(line()); }
        else if (it.kind === "number" && it.code) { const c = it.code.replace(/\s/g, ""); kids.push(grid(c.length, /^[01]+$/.test(c) ? 2 : 16)); kids.push(line()); }
        else kids.push(line());
      }
      if (key) {
        const show = it.show || it.answer;
        if (it.kind !== "choice") kids.push(p([bold("Answer: "), it.kind === "binary" ? mono(show) : new d.TextRun(show)], { indent: { left: 400 }, spacing: { after: 40 } }));
        kids.push(p(it.explain, { indent: { left: 400 }, spacing: { after: 120 } }));
      }
    });
  });
  const doc = new d.Document({
    styles: {
      default: { document: { run: { font: FONT, size: 22 } } },
      paragraphStyles: [
        { id: "Title", name: "Title", basedOn: "Normal", run: { font: FONT, size: 40, bold: true, color: "1D4ED8" }, paragraph: { spacing: { before: 0, after: 80 }, keepNext: true } },
        { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: FONT, size: 28, bold: true, color: "15803D" }, paragraph: { spacing: { before: 320, after: 120 }, keepNext: true, outlineLevel: 0 } },
      ],
    },
    sections: [{
      properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1134, bottom: 1134, left: 1134, right: 1134 } } },
      footers: { default: new d.Footer({ children: [new d.Paragraph({ alignment: d.AlignmentType.CENTER, children: [
        new d.TextRun({ text: `ComputeLounge · ${data.title} ${key ? "answer key" : "worksheet"} · page `, size: 16, color: "6B7280" }),
        new d.TextRun({ children: [d.PageNumber.CURRENT], size: 16, color: "6B7280" })] })] }) },
      children: kids,
    }],
  });
  return d.Packer.toBuffer(doc).then(buf => fs.writeFileSync(`${outDir}/${base}${key ? " Answer Key" : " Worksheet"}.docx`, buf));
}
Promise.all([build(false), build(true)]).then(() => console.log("done"));

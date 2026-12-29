// Front door of the converter: checks a file, picks the right reader, returns a PDF.
import { UserError, loadScript, freeAssets, breathe } from './util.js';
import { Pdf } from './pdf.js';
import { clearStage } from './stage.js';
import { forgetBitmaps } from './images.js';

export { UserError };
export const MAX_FILES = 100, MAX_MB = 100;
export const QUALITY = {
  small: { label: 'Small file', dpi: 96, short: 'Best for email', long: 'Best for email and uploads. Pictures are saved at about 96 DPI and lose some detail.' },
  balanced: { label: 'Balanced', dpi: 150, short: 'Best for most uses', long: 'Good for screens and everyday printing. Pictures are saved at about 150 DPI.' },
  high: { label: 'High quality', dpi: 300, short: 'Best for printing', long: 'Best for printing. Pictures stay sharp at about 300 DPI, but the file is larger.' },
};
const PICTURES = ['jpg', 'jpeg', 'jfif', 'png', 'gif', 'webp', 'bmp'];
const TYPES = [...PICTURES, 'svg', 'docx', 'xlsx', 'pptx', 'txt', 'csv', 'md', 'markdown'];
export const ACCEPT = TYPES.map(t => '.' + t).join(',');
const ext = n => (/\.([^.]+)$/.exec(n)?.[1] || '').toLowerCase();
const OLD = { doc: ['Word', '.docx'], dot: ['Word', '.docx'], xls: ['Excel', '.xlsx'], ppt: ['PowerPoint', '.pptx'], pps: ['PowerPoint', '.pptx'], rtf: ['Word', '.docx'], odt: ['your word processor', '.docx'], ods: ['your spreadsheet app', '.xlsx'], odp: ['your presentation app', '.pptx'] };
const MACRO = { docm: '.docx', xlsm: '.xlsx', pptm: '.pptx', dotx: '.docx', xltx: '.xlsx', potx: '.pptx', ppsx: '.pptx', xlsb: '.xlsx' };

export function quickCheck(file) {
  const e = ext(file.name);
  if (OLD[e]) throw new UserError(`.${e} files are not supported. Open the file in ${OLD[e][0]}, save it as ${OLD[e][1]}, then add the new file here.`);
  if (MACRO[e]) throw new UserError(`.${e} files are not supported. Open the file, save it as ${MACRO[e]}, then add the new file here.`);
  if (e === 'pdf') throw new UserError('This file is already a PDF.');
  if (/^hei[cf]$/.test(e)) throw new UserError('HEIC photos are not supported. Export or share the photo as a JPG first.');
  if (!TYPES.includes(e)) throw new UserError(e ? `.${e} files are not supported.` : 'This file has no ending such as .docx or .jpg, so its type is not known.');
  if (!file.size) throw new UserError('This file is empty.');
  if (file.size > MAX_MB * 1048576) throw new UserError(`This file is too large. The limit is ${MAX_MB} MB.`);
}

let busy = Promise.resolve();
export function convertFile(file, settings, opts = {}) {
  const job = busy.then(() => run(file, settings, opts));
  busy = job.catch(() => {});
  return job;
}
async function run(file, settings, { onProgress, signal } = {}) {
  quickCheck(file);
  const progress = (f, t) => onProgress?.(Math.min(1, Math.max(0, f)), t || 'Converting');
  const notes = [], e = ext(file.name);
  try {
    progress(0.02, 'Getting ready');
    await breathe(signal, true);
    await Promise.all([loadScript('pdf-lib.min.js'), loadScript('fontkit.umd.min.js')]);
    const pdf = await new Pdf(settings, signal).start(file.name.replace(/\.[^.]+$/, ''));
    const ctx = { notes, signal, progress: (f, t) => progress(0.05 + f * 0.9, t) };
    if (PICTURES.includes(e)) await (await import('./simple.js')).image(file, pdf, settings, ctx);
    else if (e === 'svg') await (await import('./simple.js')).svg(file, pdf, settings, ctx);
    else if (e === 'txt') await (await import('./simple.js')).text(file, pdf, settings, ctx);
    else if (e === 'csv') await (await import('./simple.js')).csv(file, pdf, settings, ctx);
    else if (e === 'md' || e === 'markdown') await (await import('./simple.js')).markdown(file, pdf, settings, ctx);
    else if (e === 'docx') await (await import('./docx.js')).docx(file, pdf, settings, ctx);
    else if (e === 'xlsx') await (await import('./xlsx.js')).xlsx(file, pdf, settings, ctx);
    else await (await import('./pptx.js')).pptx(file, pdf, settings, ctx);
    if (!pdf.pages) throw new UserError('There is nothing in this file to show.');
    progress(0.96, 'Finishing the PDF');
    const bytes = await pdf.finish();
    progress(1, 'Done');
    return { bytes, pages: pdf.pages, notes: [...new Set(notes)] };
  } catch (err) {
    if (err instanceof RangeError && /memory|allocation|array length|string length/i.test(err.message)) throw new UserError('This file is too large for this device. Close other tabs or split the file, then try again.');
    throw err;
  } finally {
    clearStage(); freeAssets(); forgetBitmaps();
  }
}

export async function mergePdfs(list, { onProgress } = {}) {
  await loadScript('pdf-lib.min.js');
  const { PDFDocument } = window.PDFLib, out = await PDFDocument.create();
  out.setTitle('Merged document', { showInWindowTitleBar: true }); out.setCreator('File to PDF Converter'); out.setProducer('pdf-lib');
  for (let i = 0; i < list.length; i++) {
    const d = await PDFDocument.load(list[i].bytes, { updateMetadata: false });
    for (const p of await out.copyPages(d, d.getPageIndices())) out.addPage(p);
    onProgress?.((i + 1) / list.length, `Joining ${list[i].name}`);
    await breathe(null, true);
  }
  return out.save({ addDefaultPage: false });
}
export async function zipFiles(list) {
  await loadScript('jszip.min.js');
  const z = new window.JSZip();
  for (const f of list) z.file(f.name, f.bytes);
  return z.generateAsync({ type: 'blob', compression: 'STORE' });
}

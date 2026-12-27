// js/project/files.js
// Owner: task 10. C.Files: saving a project or challenge to a file and opening one again.
(function (C) {
  'use strict';

  function fileName(title, ending) {
    const base = String(title || '').toLowerCase().replace(/\s+/g, '-').replace(/[^a-z0-9-]/g, '')
      .replace(/-+/g, '-').replace(/^-+|-+$/g, '');
    return (base || 'project') + ending;
  }

  function download(name, text, mime) {
    const url = URL.createObjectURL(new Blob([text], { type: mime || 'application/json' }));
    const link = C.util.el('a', { href: url, download: name });
    link.hidden = true;
    document.body.appendChild(link);
    link.click();
    link.remove();
    setTimeout(function () { URL.revokeObjectURL(url); }, 30000);
  }

  function toast(message, kind) {
    if (C.Dialogs && C.Dialogs.toast) C.Dialogs.toast(message, { kind: kind || 'ok' });
  }

  // Text still being typed in a box counts too: leaving the box stores it.
  function commitTyping() {
    const active = document.activeElement;
    if (active && active.tagName === 'INPUT' && active.type !== 'file') {
      active.blur();
      active.focus();
    }
  }

  function saveProject() {
    commitTyping();
    if (C.Editor && C.Editor.save) C.Editor.save();
    const project = C.Store.getProject();
    if (!project) return false;
    const name = fileName(project.title, '.clackety.json');
    try {
      const text = JSON.stringify(project);
      download(name, text, 'application/json');
      if (text.length > C.Validate.maxFileSize) {
        toast('This project is very big. Clackety may not be able to open the file. Remove some pictures and save again.', 'error');
        return true;
      }
    } catch (err) {
      console.error('Clackety: could not make the file', err);
      toast('The file could not be made. Your project has not changed.', 'error');
      return false;
    }
    if (C.Storage) C.Storage.markSaved();
    toast('Saved a file called ' + name + '. Look in your downloads.');
    return true;
  }

  function saveChallenge(challenge) {
    const name = fileName(challenge.title, '.challenge.json');
    download(name, JSON.stringify(challenge), 'application/json');
    toast('Saved a file called ' + name + '. Look in your downloads.');
    return true;
  }

  // Asks first when the free project has work that is not in a file.
  async function mayReplace(title, ok) {
    if (!C.Storage || !(await C.Storage.hasUnsaved())) return true;
    return C.Dialogs.confirm({
      title: title,
      message: 'Your current work will be replaced. Save it to a file first if you want to keep it.',
      ok: ok, cancel: 'Cancel', danger: true
    });
  }

  function say(message) {
    return C.Dialogs.alert(message, 'Open a file');
  }

  function showNotes(notes) {
    if (notes.length) C.Dialogs.alert(['The project opened, but some parts were repaired:'].concat(notes).join('\n'), 'Open a file');
  }

  async function openFile(file) {
    if (!file) return false;
    if (file.size > C.Validate.maxFileSize) {
      say(C.Validate.messages.tooBig);
      return false;
    }
    let data;
    try {
      data = JSON.parse((await file.text()).replace(/^\uFEFF/, ''));
    } catch (err) {
      say(C.Validate.messages.damaged);
      return false;
    }
    try {
      if (data && typeof data === 'object' && data.format === 'clackety-challenge') {
        const result = C.Validate.challenge(data);
        if (!result.ok) { say(result.message); return false; }
        if (!C.ChallengePanel || !C.ChallengePanel.open) { say('Challenges cannot be opened here yet.'); return false; }
        await C.ChallengePanel.open(result.challenge);
        showNotes(result.notes);
        return true;
      }
      const result = C.Validate.project(data);
      if (!result.ok) { say(result.message); return false; }
      if (!(await mayReplace('Open this file?', 'Open the file'))) return false;
      if (C.Player && C.Player.stop) C.Player.stop();
      C.Store.setProject(result.project, { slot: 'free', reason: 'open' });
      showNotes(result.notes);
      return true;
    } catch (err) {
      console.error('Clackety: could not open a file', err);
      say(C.Validate.messages.damaged);
      return false;
    }
  }

  function openDialog() {
    const input = document.getElementById('file-open');
    input.value = ''; // so that choosing the same file again still counts
    input.click(); // C.ProjectMenu listens for the choice
  }

  C.Files = {
    saveProject: saveProject,
    saveChallenge: saveChallenge,
    openDialog: openDialog,
    openFile: openFile,
    download: download,
    mayReplace: mayReplace,
    fileName: fileName
  };
})(globalThis.Clackety = globalThis.Clackety || {});

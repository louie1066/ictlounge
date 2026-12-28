// js/ui/project-menu.js
// C.ProjectMenu: the Project button, the project name box and the "Saved" note.
(function (C) {
  'use strict';

  const $ = function (id) { return document.getElementById(id); };

  function stop() {
    if (C.Player && C.Player.stop) C.Player.stop();
  }

  async function newProject() {
    if (!(await C.Files.mayReplace('Start a new project?', 'New project'))) return false;
    stop();
    C.Store.setProject(C.Store.newProject(), { slot: 'free', reason: 'new' });
    return true;
  }

  async function openExample(example) {
    const result = C.Validate.project(example.project);
    if (!result.ok) {
      C.Dialogs.alert('That example could not be opened.');
      return false;
    }
    if (!(await C.Files.mayReplace('Open the example?', 'Open the example'))) return false;
    stop();
    C.Store.setProject(result.project, { slot: 'free', reason: 'example' });
    if (example.how) C.Dialogs.toast(example.how);
    return true;
  }

  // Open asks about unsaved work only once a good file is chosen (C.Files.openFile).
  function items() {
    const list = [
      { label: 'New', icon: 'plus', fn: newProject },
      { label: 'Open…', icon: 'upload', fn: C.Files.openDialog },
      { label: 'Save to a file', icon: 'download', fn: C.Files.saveProject },
      { label: 'Export as web page', icon: 'stage', fn: C.Export.save }
    ];
    C.Content.list('example').forEach(function (example) {
      list.push({ label: 'Example: ' + example.title, icon: 'project', fn: function () { openExample(example); } });
    });
    return list;
  }

  // ---------- project name ----------

  function commitTitle() {
    const input = $('project-title');
    const project = C.Store.getProject();
    if (!project) return;
    C.Store.setTitle(input.value);
    input.value = C.Store.getProject().title;
  }

  function titleBox() {
    const input = $('project-title');
    input.addEventListener('change', commitTitle);
    input.addEventListener('blur', commitTitle);
    input.addEventListener('keydown', function (event) {
      if (event.key === 'Enter') {
        event.preventDefault();
        commitTitle();
        input.blur();
      } else if (event.key === 'Escape') {
        event.preventDefault();
        event.stopPropagation();
        input.value = C.Store.getProject().title;
        input.blur();
      }
    });
  }

  function note(text) {
    const box = $('save-note');
    if (box.textContent !== text) box.textContent = text;
  }

  function init() {
    const button = $('btn-project');
    button.setAttribute('aria-haspopup', 'menu');
    button.setAttribute('aria-expanded', 'false');
    button.addEventListener('click', function () { C.Dialogs.menu(button, items()); });
    titleBox();
    const picker = $('file-open');
    picker.addEventListener('change', function () {
      const file = picker.files && picker.files[0];
      picker.value = '';
      if (file) C.Files.openFile(file);
    });
    C.Bus.on('storage:saved', function () { note('Saved'); });
    C.Bus.on('storage:error', function () { note('Not saved'); });
  }

  C.ProjectMenu = { init: init, newProject: newProject, openExample: openExample };
})(globalThis.Clackety = globalThis.Clackety || {});

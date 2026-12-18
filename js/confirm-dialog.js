/* Confirm popup for actions that throw work away (Reset, Clear, Delete page, New game, choosing a different file).
   window.siteConfirm({ title, message, confirmText, cancelText }) shows a popup on the page and returns a Promise that
   becomes true when the visitor presses the confirm button, and false for Cancel, Esc or a click outside the popup.
   It uses the browser's <dialog> element, so the page behind cannot be used while it is open, Tab stays inside it,
   and Esc closes it. Cancel has the focus first, so pressing Enter by mistake keeps the visitor's work.
   If <dialog> is missing (very old browsers) it falls back to the browser's own confirm box. Styles: "Confirm popup" in css/styles.css. */
(function () {
  "use strict";

  window.siteConfirm = function (options) {
    options = options || {};
    var message = options.message || "Are you sure?";
    if (typeof HTMLDialogElement !== "function") {
      return Promise.resolve(window.confirm(message));
    }
    return new Promise(function (resolve) {
      var dialog = document.createElement("dialog");
      dialog.className = "cd-dialog";
      dialog.setAttribute("aria-labelledby", "cd-title");
      dialog.setAttribute("aria-describedby", "cd-message");

      var title = document.createElement("h2");
      title.id = "cd-title";
      title.className = "cd-title";
      title.textContent = options.title || "Are you sure?";
      var text = document.createElement("p");
      text.id = "cd-message";
      text.className = "cd-message";
      text.textContent = message;

      var buttons = document.createElement("div");
      buttons.className = "cd-buttons";
      var cancel = document.createElement("button");
      cancel.type = "button";
      cancel.className = "quiz-button pdf-secondary cd-cancel";
      cancel.textContent = options.cancelText || "Cancel";
      var confirm = document.createElement("button");
      confirm.type = "button";
      confirm.className = "quiz-button cd-confirm";
      confirm.textContent = options.confirmText || "Yes, continue";
      buttons.appendChild(cancel);
      buttons.appendChild(confirm);

      dialog.appendChild(title);
      dialog.appendChild(text);
      dialog.appendChild(buttons);

      var answer = false;
      var previous = document.activeElement;
      cancel.addEventListener("click", function () { dialog.close(); });
      confirm.addEventListener("click", function () { answer = true; dialog.close(); });
      // A click on the dark area around the popup counts as Cancel.
      dialog.addEventListener("click", function (event) { if (event.target === dialog) { dialog.close(); } });
      dialog.addEventListener("close", function () {
        dialog.remove();
        if (previous && previous.focus && document.contains(previous)) { try { previous.focus({ preventScroll: true }); } catch (e) { /* nothing to focus */ } }
        resolve(answer);
      });

      // A full screen editor shows only its own parts, so the popup goes inside whatever is in full screen.
      (document.fullscreenElement || document.body).appendChild(dialog);
      dialog.showModal();
      cancel.focus();
    });
  };
}());

/* Contact form: checks the fields, then sends the message from the page through Web3Forms, which emails it to
   the inbox linked to the public form key in pages/contact.html. */
(function () {
  var form = document.getElementById("contact-form");
  if (!form) return;

  var address = form.getAttribute("data-email");

  // A link such as contact.html?topic=report-a-problem&guide=Title (from the "Report a problem" line at the
  // bottom of each guide) selects that topic and starts the message with the guide's name.
  var params = new URLSearchParams(window.location.search);
  var topicSelect = form.elements["topic"];
  var messageBox = form.elements["message"];
  if (params.get("topic") === "report-a-problem" && topicSelect) {
    for (var i = 0; i < topicSelect.options.length; i++) {
      if (topicSelect.options[i].text === "Report a problem") topicSelect.selectedIndex = i;
    }
  }
  var guideTitle = (params.get("guide") || "").slice(0, 200);
  if (guideTitle && messageBox && !messageBox.value) {
    // Set as plain text, never as HTML, so nothing in the link can run as code.
    messageBox.value = "Guide: " + guideTitle + "\n\nWhat is wrong or unclear: ";
  }

  var MAX = messageBox.maxLength;
  var startText = messageBox.value;   // the "Guide: ..." text above, if any; on its own it is not a message
  var button = form.querySelector('button[type="submit"]');
  var status = document.getElementById("cf-status");
  form.noValidate = true;             // use the messages below instead of the browser's own pop-ups

  function count() {
    document.getElementById("cf-count").textContent = messageBox.value.length + " / " + MAX;
  }
  messageBox.addEventListener("input", count);
  count();

  // Shows or clears the red line under one field. Returns true when the field is fine.
  function setError(field, text) {
    document.getElementById(field.id + "-err").textContent = text;
    field.setAttribute("aria-invalid", text ? "true" : "false");
    return !text;
  }

  // Pop-up that closes after a few seconds or with its x button.
  function showToast(text) {
    var toast = document.createElement("div");
    toast.className = "form-toast";
    toast.textContent = text;
    var close = document.createElement("button");
    close.type = "button";
    close.setAttribute("aria-label", "Close message");
    close.textContent = "\u00d7";
    close.addEventListener("click", function () { toast.remove(); });
    toast.appendChild(close);
    document.body.appendChild(toast);
    setTimeout(function () { toast.remove(); }, 6000);
  }

  form.addEventListener("submit", function (event) {
    event.preventDefault();
    if (button.disabled) return;      // already sending

    var name = form.elements["name"];
    var email = form.elements["email"];
    var message = messageBox.value.trim();
    var okName = setError(name, name.value.trim() ? "" : "Please enter your name.");
    var okEmail = setError(email, /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email.value.trim()) ? "" : "Please enter a valid email address.");
    var okMessage = setError(messageBox,
      message.length < 10 ? "Please write at least 10 characters." :
      startText && message === startText.trim() ? "Please say what is wrong or unclear." : "");
    status.textContent = "";
    if (!(okName && okEmail && okMessage)) {
      (!okName ? name : !okEmail ? email : messageBox).focus();
      return;
    }

    var data = {};
    new FormData(form).forEach(function (value, key) { data[key] = value.trim(); });
    if (data.botcheck) {              // hidden spam-trap field was filled in: send nothing
      status.textContent = "Thanks! Your message has been sent.";
      return;
    }
    delete data.botcheck;
    data.subject = "[Compute Lounge] " + data.topic + " from " + data.name.replace(/\s+/g, " ");
    data.replyto = data.email;

    button.disabled = true;
    status.textContent = "Sending...";
    fetch(form.action, {
      method: "POST",
      headers: { "Content-Type": "application/json", "Accept": "application/json" },
      body: JSON.stringify(data)
    })
      .then(function (response) { return response.json(); })
      .then(function (result) {
        if (!result.success) throw new Error(result.message || "failed");
        form.reset();
        messageBox.value = "";
        startText = "";
        count();
        status.textContent = "Thanks! Your message has been sent.";
        showToast("Thanks! Your message has been sent.");
      })
      .catch(function () {            // the typed message stays in the form
        status.textContent = "Sorry, the message did not send. Please try again, or email " + address + ".";
      })
      .then(function () { button.disabled = false; });
  });
})();

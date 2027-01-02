// Year in the footer
document.querySelector("#year").textContent = new Date().getFullYear();

// Read more button
const moreButton = document.querySelector("#more-button");
const moreText = document.querySelector("#more-text");
moreButton.addEventListener("click", function () {
  moreText.hidden = !moreText.hidden;
  if (moreText.hidden) {
    moreButton.textContent = "Read more";
  } else {
    moreButton.textContent = "Show less";
  }
});

// Phone menu
const menuButton = document.querySelector("#menu-button");
const menu = document.querySelector("#menu");
menuButton.addEventListener("click", function () {
  const isOpen = menu.classList.toggle("open");
  menuButton.setAttribute("aria-expanded", isOpen);
});
menu.addEventListener("click", function () {
  menu.classList.remove("open");
  menuButton.setAttribute("aria-expanded", false);
});

// Photo gallery
const photos = document.querySelectorAll("#gallery figure");
const photoNumber = document.querySelector("#photo-number");
let current = 0;
function showPhoto(number) {
  if (number === photos.length) {
    number = 0;
  }
  if (number < 0) {
    number = photos.length - 1;
  }
  photos[current].hidden = true;
  current = number;
  photos[current].hidden = false;
  photoNumber.textContent = "Photo " + (current + 1) + " of " + photos.length;
}
document.querySelector("#next").addEventListener("click", function () {
  showPhoto(current + 1);
});
document.querySelector("#previous").addEventListener("click", function () {
  showPhoto(current - 1);
});

// Plant finder
const search = document.querySelector("#search");
const plants = document.querySelectorAll("#plant-list li");
const result = document.querySelector("#result");
search.addEventListener("input", function () {
  const word = search.value.trim().toLowerCase();
  let found = 0;
  for (const plant of plants) {
    plant.hidden = !plant.textContent.toLowerCase().includes(word);
    if (!plant.hidden) {
      found = found + 1;
    }
  }
  if (found === 0) {
    result.textContent = "No plants found. Try a different word.";
  } else {
    result.textContent = "Plants found: " + found;
  }
});

// Are we open today?
const openToday = document.querySelector("#open-today");
const today = new Date().getDay();
const dayNames = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];
if (today === 6) {
  openToday.textContent = "We are open today, from 9 am to 1 pm.";
} else {
  openToday.textContent = "Today is " + dayNames[today] + ". We are closed. See you on Saturday!";
}

// Countdown
const countdown = document.querySelector("#countdown");
function nextGardenDay() {
  const date = new Date();
  date.setDate(date.getDate() + 6 - date.getDay());
  date.setHours(9, 0, 0, 0);
  if (date < new Date()) {
    date.setDate(date.getDate() + 7);
  }
  return date;
}
function showCountdown() {
  const left = Math.floor((nextGardenDay() - new Date()) / 1000);
  const days = Math.floor(left / 86400);
  const hours = Math.floor(left / 3600) % 24;
  const minutes = Math.floor(left / 60) % 60;
  const seconds = left % 60;
  countdown.textContent = "Next garden day in " + days + " d " + hours + " h " + minutes + " min " + seconds + " s";
}
showCountdown();
setInterval(showCountdown, 1000);

// Visit form
const form = document.querySelector("#visit-form");
const visitorBox = document.querySelector("#visitor");
const peopleBox = document.querySelector("#people");
const formMessage = document.querySelector("#form-message");
form.addEventListener("submit", function (event) {
  event.preventDefault();
  const visitor = visitorBox.value.trim();
  const people = Number(peopleBox.value);
  if (visitor === "") {
    formMessage.textContent = "Please type your name.";
    visitorBox.focus();
  } else if (people < 1 || people > 10 || !Number.isInteger(people)) {
    formMessage.textContent = "Please type a whole number from 1 to 10.";
    peopleBox.focus();
  } else {
    formMessage.textContent = "Thank you, " + visitor + "! Number of visitors: " + people + ". This is a practice form, so nothing was sent.";
  }
});

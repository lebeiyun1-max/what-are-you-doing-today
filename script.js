const greetButton = document.getElementById("greetButton");
const message = document.getElementById("message");
const noteForm = document.getElementById("noteForm");
const noteText = document.getElementById("noteText");
const noteList = document.getElementById("noteList");
const STORAGE_KEY = "youTodayNotes";

let notes = JSON.parse(localStorage.getItem(STORAGE_KEY)) || [];

function saveNotes() {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(notes));
}

function showMessage(text) {
  message.textContent = text;
  message.style.display = "block";
}

function hideMessage() {
  message.textContent = "";
  message.style.display = "none";
}

greetButton.addEventListener("click", () => {
  const now = new Date();
  showMessage(`今天是 ${now.toLocaleDateString()}，歡迎來到你的網頁！`);
});

noteForm.addEventListener("submit", (event) => {
  event.preventDefault();
  hideMessage();
  const text = noteText.value.trim();
  if (!text) {
    alert("請先輸入留言內容。");
    return;
  }

  const note = {
    id: Date.now(),
    text,
    createdAt: new Date().toISOString(),
  };

  notes.unshift(note);
  saveNotes();
  noteText.value = "";
  renderNotes();
});

function renderNotes() {
  noteList.innerHTML = "";
  if (notes.length === 0) {
    noteList.innerHTML = `<p>目前還沒有留言，快來當第一個留言的人！</p>`;
    return;
  }

  notes.forEach((note) => {
    noteList.appendChild(createNoteElement(note));
  });
}

function createNoteElement(note) {
  const card = document.createElement("article");
  card.className = "sticky-note";

  const header = document.createElement("div");
  header.className = "note-header";
  header.innerHTML = `<h3>便利貼留言</h3><span>${new Date(note.createdAt).toLocaleString()}</span>`;

  const body = document.createElement("p");
  body.className = "note-text";
  body.textContent = note.text;

  card.append(header, body);
  return card;
}

window.addEventListener("DOMContentLoaded", () => {
  renderNotes();
});

const noteForm = document.querySelector("#note-form");
const askForm = document.querySelector("#ask-form");
const noteStatus = document.querySelector("#note-status");
const answerEl = document.querySelector("#answer");
const matchesEl = document.querySelector("#matches");

noteForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  noteStatus.textContent = "Indexing note...";

  const payload = {
    title: document.querySelector("#title").value,
    content: document.querySelector("#content").value,
  };

  const response = await fetch("/api/notes", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });

  const data = await response.json();
  noteStatus.textContent = `${data.message} ${data.chunks_added} chunks added.`;
  noteForm.reset();
});

askForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  answerEl.textContent = "Searching indexed notes...";
  matchesEl.innerHTML = "";

  const payload = {
    question: document.querySelector("#question").value,
  };

  const response = await fetch("/api/ask", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });

  const data = await response.json();
  answerEl.textContent = data.answer;

  for (const match of data.matches) {
    const li = document.createElement("li");
    li.textContent = `${match.title} | chunk ${match.chunk_id} | score ${match.score} | ${match.chunk}`;
    matchesEl.appendChild(li);
  }
});

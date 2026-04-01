import { api, attachLogout, formatDate, loadCurrentUser, renderList, renderProfileDock } from "/static/js/user.js";

attachLogout();

async function boot() {
  const user = await loadCurrentUser();
  renderProfileDock(user);
  await loadHistory();
}

async function loadHistory() {
  const history = await api("/api/writing/history");
  renderList(
    "writing-history",
    history.items,
    (item) => `
      <div class="list-item">
        <h4>${item.headline}</h4>
        <p>${item.content_type.replaceAll("_", " ")}</p>
        <p class="muted">${formatDate(item.created_at)}</p>
      </div>
    `,
    "No writing drafts yet."
  );
}

document.getElementById("writing-form")?.addEventListener("submit", async (event) => {
  event.preventDefault();
  const payload = {
    topic: document.getElementById("writing-topic").value.trim(),
    content_type: document.getElementById("writing-type").value,
    tone: document.getElementById("writing-tone").value,
    include_bullets: document.getElementById("writing-bullets").checked,
  };
  const result = await api("/api/writing/generate", {
    method: "POST",
    body: JSON.stringify(payload),
  });
  document.getElementById("writing-headline").textContent = result.headline;
  document.getElementById("writing-body").textContent = result.body;
  renderList(
    "writing-outline",
    result.outline,
    (item) => `<div class="list-item"><p>${item}</p></div>`,
    "No outline yet."
  );
  renderList(
    "writing-bullet-output",
    result.bullet_points,
    (item) => `<div class="list-item"><p>${item}</p></div>`,
    "Bullet points were not requested for this draft."
  );
  await loadHistory();
});

boot().catch(console.error);

import { api, attachLogout, formatDate, loadCurrentUser, renderList, renderProfileDock } from "/static/js/user.js";

attachLogout();

async function boot() {
  const user = await loadCurrentUser();
  renderProfileDock(user);
  await loadHistory();
}

async function loadHistory() {
  const history = await api("/api/research/history");
  renderList(
    "research-history",
    history.items,
    (item) => `
      <div class="list-item">
        <h4>${item.topic}</h4>
        <p>${item.summary}</p>
        <p class="muted">${formatDate(item.created_at)}</p>
      </div>
    `,
    "No research runs yet."
  );
}

function renderResearch(payload) {
  document.getElementById("research-score").textContent = `${payload.trend_score}/100`;
  document.getElementById("research-summary").textContent = payload.summary;
  renderList(
    "research-steps",
    payload.next_steps,
    (item) => `<div class="list-item"><p>${item}</p></div>`,
    "No next steps yet."
  );
  renderList(
    "research-trends",
    payload.matched_trends,
    (item) => `
      <div class="list-item">
        <h4>${item.topic}</h4>
        <p>${item.platform}</p>
        <p class="muted">${item.angle}</p>
      </div>
    `,
    "No matched trends yet."
  );
  renderList(
    "research-sources",
    payload.sources,
    (item) => `
      <div class="list-item">
        <h4>${item.title}</h4>
        <p>${item.snippet}</p>
      </div>
    `,
    "No sources yet."
  );
}

document.getElementById("research-form")?.addEventListener("submit", async (event) => {
  event.preventDefault();
  const topic = document.getElementById("research-topic").value.trim();
  const payload = await api("/api/research/analyze", {
    method: "POST",
    body: JSON.stringify({ topic }),
  });
  renderResearch(payload);
  await loadHistory();
});

document.getElementById("auto-research")?.addEventListener("click", async () => {
  const topic = document.getElementById("research-topic").value.trim() || "creator productivity";
  const payload = await api("/api/research/auto", {
    method: "POST",
    body: JSON.stringify({ topic }),
  });
  renderResearch(payload);
  await loadHistory();
});

boot().catch(console.error);

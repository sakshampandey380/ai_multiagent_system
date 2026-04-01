import { api, attachLogout, formatDate, loadCurrentUser, renderList, renderProfileDock } from "/static/js/user.js";

attachLogout();

const journeyButton = document.getElementById("launch-journey");
const journeyForm = document.getElementById("journey-form");

if (journeyButton && journeyForm) {
  let timer = null;
  const launch = async () => {
    const niche = document.getElementById("journey-niche")?.value || "";
    await api("/api/agents/journey", {
      method: "POST",
      body: JSON.stringify({ niche }),
    });
    window.location.href = "/dashboard";
  };
  journeyButton.addEventListener("mouseenter", () => {
    timer = window.setTimeout(launch, 700);
  });
  journeyButton.addEventListener("mouseleave", () => {
    if (timer) window.clearTimeout(timer);
  });
  journeyForm.addEventListener("submit", async (event) => {
    event.preventDefault();
    await launch();
  });
}

async function loadDashboard() {
  const marker = document.getElementById("dashboard-page");
  if (!marker) return;
  const [user, dashboard, notifications] = await Promise.all([
    loadCurrentUser(),
    api("/api/user/dashboard"),
    api("/api/notifications"),
  ]);
  renderProfileDock(user);
  document.getElementById("welcome-name").textContent = user.name;
  document.getElementById("stat-research").textContent = dashboard.stats.research_runs;
  document.getElementById("stat-content").textContent = dashboard.stats.content_items;
  document.getElementById("stat-emails").textContent = dashboard.stats.email_items;
  document.getElementById("stat-notifications").textContent = dashboard.stats.unread_notifications;

  renderList(
    "recent-logs",
    dashboard.recent_logs,
    (item) => `
      <div class="list-item">
        <h4>${item.agent_name.replaceAll("_", " ")}</h4>
        <p>${item.task}</p>
        <p class="muted">${item.result}</p>
        <p class="muted">${formatDate(item.created_at)}</p>
      </div>
    `,
    "Use any agent and your history will appear here."
  );

  renderList(
    "recent-research",
    dashboard.recent_research,
    (item) => `
      <div class="list-item">
        <h4>${item.topic}</h4>
        <p>${item.summary}</p>
      </div>
    `,
    "No research history yet."
  );

  renderList(
    "recent-content",
    dashboard.recent_content,
    (item) => `
      <div class="list-item">
        <h4>${item.topic}</h4>
        <p>${item.content_type.replaceAll("_", " ")}</p>
        <p class="muted">${formatDate(item.created_at)}</p>
      </div>
    `,
    "No drafts generated yet."
  );

  renderList(
    "notifications-list",
    notifications.items,
    (item) => `
      <div class="list-item">
        <h4>${item.title}</h4>
        <p>${item.message}</p>
        <p class="muted">${formatDate(item.created_at)}</p>
      </div>
    `,
    "Your notifications will show up here."
  );
}

loadDashboard().catch((error) => {
  console.error(error);
});

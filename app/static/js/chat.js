import { api, attachLogout, renderList, loadCurrentUser, renderProfileDock } from "/static/js/user.js";

attachLogout();

async function boot() {
  const user = await loadCurrentUser();
  renderProfileDock(user);
  await loadHistory();
}

async function loadHistory() {
  const history = await api("/api/chat/history");
  renderList(
    "chat-history",
    history.items,
    (item) => `
      <div class="list-item">
        <h4>${item.message}</h4>
        <p>${item.response}</p>
      </div>
    `,
    "Ask the assistant anything about your content workflow."
  );
}

document.getElementById("chat-form")?.addEventListener("submit", async (event) => {
  event.preventDefault();
  const input = document.getElementById("chat-message");
  await api("/api/chat", {
    method: "POST",
    body: JSON.stringify({ message: input.value.trim() }),
  });
  input.value = "";
  await loadHistory();
});

boot().catch(console.error);

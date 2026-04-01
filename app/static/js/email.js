import { api, attachLogout, formatDate, loadCurrentUser, renderList, renderProfileDock } from "/static/js/user.js";

attachLogout();

async function boot() {
  const user = await loadCurrentUser();
  renderProfileDock(user);
  await loadInbox();
}

async function loadInbox() {
  const inbox = await api("/api/email/list");
  renderList(
    "email-list",
    inbox.items,
    (item) => `
      <button class="list-item email-select" data-email-id="${item.id}">
        <h4>${item.subject}</h4>
        <p>${item.sender_email}</p>
        <p class="muted">${formatDate(item.received_at)}</p>
      </button>
    `,
    "Import or add an email to begin."
  );
  document.querySelectorAll(".email-select").forEach((button) => {
    button.addEventListener("click", async () => {
      const result = await api(`/api/email/${button.dataset.emailId}/summarize`, { method: "POST" });
      document.getElementById("email-summary").textContent = result.summary;
      document.getElementById("email-urgency").textContent = result.urgency;
      renderList(
        "reply-options",
        result.replies,
        (item) => `
          <div class="list-item">
            <h4>${item.label}</h4>
            <p class="output-box">${item.body}</p>
          </div>
        `,
        "Reply options will appear here."
      );
    });
  });
}

document.getElementById("email-form")?.addEventListener("submit", async (event) => {
  event.preventDefault();
  const payload = {
    sender_email: document.getElementById("email-sender").value.trim(),
    subject: document.getElementById("email-subject").value.trim(),
    body: document.getElementById("email-body").value.trim(),
  };
  await api("/api/email/import", {
    method: "POST",
    body: JSON.stringify(payload),
  });
  event.target.reset();
  await loadInbox();
});

boot().catch(console.error);

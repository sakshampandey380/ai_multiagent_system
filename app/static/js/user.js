const jsonHeaders = { "Content-Type": "application/json" };

export async function api(path, options = {}) {
  const response = await fetch(path, {
    credentials: "same-origin",
    headers: { ...jsonHeaders, ...(options.headers || {}) },
    ...options,
  });
  if (response.status === 401) {
    window.location.href = "/login";
    return null;
  }
  const payload = await response.json().catch(() => ({}));
  if (!response.ok) {
    throw new Error(payload.detail || "Something went wrong");
  }
  return payload;
}

export function escapeHtml(value = "") {
  return value
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

export function formatDate(value) {
  if (!value) return "";
  return new Date(value).toLocaleString();
}

export async function loadCurrentUser() {
  return api("/api/user/me");
}

export async function logout() {
  const payload = await api("/api/auth/logout", { method: "POST" });
  if (payload?.redirect) {
    window.location.href = payload.redirect;
  }
}

export function attachLogout(buttonId = "logout-button") {
  const button = document.getElementById(buttonId);
  if (!button) return;
  button.addEventListener("click", logout);
}

export function renderProfileDock(user) {
  const dock = document.getElementById("profile-dock");
  if (!dock || !user) return;
  const initial = (user.name || "U").charAt(0).toUpperCase();
  dock.innerHTML = `
    <div class="profile-card fade-up">
      <div class="avatar">${escapeHtml(initial)}</div>
      <div>
        <h4>${escapeHtml(user.name || "User")}</h4>
        <div class="profile-email">${escapeHtml(user.email || "")}</div>
      </div>
    </div>
  `;
}

export function renderList(containerId, items, mapper, emptyText = "Nothing here yet.") {
  const node = document.getElementById(containerId);
  if (!node) return;
  if (!items || !items.length) {
    node.innerHTML = `<div class="empty-state">${escapeHtml(emptyText)}</div>`;
    return;
  }
  node.innerHTML = items.map(mapper).join("");
}

export function showMessage(nodeId, message, tone = "muted") {
  const node = document.getElementById(nodeId);
  if (!node) return;
  node.textContent = message;
  node.className = tone === "error" ? "muted" : "muted";
}

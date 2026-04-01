import { api, formatDate, renderList } from "/static/js/user.js";

export async function hydrateNotifications(containerId) {
  const payload = await api("/api/notifications");
  renderList(
    containerId,
    payload.items,
    (item) => `
      <div class="list-item">
        <h4>${item.title}</h4>
        <p>${item.message}</p>
        <p class="muted">${formatDate(item.created_at)}</p>
      </div>
    `,
    "No notifications yet."
  );
}

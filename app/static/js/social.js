import { api, attachLogout, loadCurrentUser, renderList, renderProfileDock } from "/static/js/user.js";

attachLogout();

async function boot() {
  const user = await loadCurrentUser();
  renderProfileDock(user);
  const trends = await api("/api/social/trends");
  renderList(
    "market-trends",
    trends.items,
    (item) => `
      <div class="list-item">
        <h4>${item.topic}</h4>
        <p>${item.platform}</p>
        <p class="muted">Popularity: ${Math.round(item.popularity_score)}</p>
      </div>
    `,
    "Trend signals will appear here."
  );
}

document.getElementById("social-form")?.addEventListener("submit", async (event) => {
  event.preventDefault();
  const platforms = Array.from(document.querySelectorAll("[name='platform']:checked")).map((item) => item.value);
  const payload = {
    niche: document.getElementById("social-niche").value.trim(),
    goal: document.getElementById("social-goal").value.trim(),
    social_links: {
      linkedin: document.getElementById("link-linkedin").value.trim(),
      twitter: document.getElementById("link-twitter").value.trim(),
      youtube: document.getElementById("link-youtube").value.trim(),
      instagram: document.getElementById("link-instagram").value.trim(),
    },
    platforms,
  };
  const result = await api("/api/social/analyze", {
    method: "POST",
    body: JSON.stringify(payload),
  });
  renderList(
    "social-ideas",
    result.ideas,
    (item) => `
      <div class="list-item">
        <h4>#${item.rank} ${item.title}</h4>
        <p>${item.platform}</p>
        <p>${item.hook}</p>
        <p class="muted">${item.why_it_works}</p>
      </div>
    `,
    "No ideas yet."
  );
  document.getElementById("linkedin-post").textContent = result.linkedin_post;
  document.getElementById("twitter-post").textContent = result.twitter_post;
  renderList(
    "trending-videos",
    result.trending_videos,
    (item) => `
      <div class="list-item">
        <h4>${item.title}</h4>
        <p>${item.reason}</p>
      </div>
    `,
    "No video ideas yet."
  );
});

boot().catch(console.error);

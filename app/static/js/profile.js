import { api, attachLogout, loadCurrentUser, renderProfileDock } from "/static/js/user.js";

attachLogout();

async function loadReferenceData() {
  return api("/api/user/reference-data");
}

async function bootProfile() {
  const user = await loadCurrentUser();
  renderProfileDock(user);
  const summaryName = document.getElementById("profile-name");
  if (summaryName) {
    document.getElementById("profile-name").textContent = user.name;
    document.getElementById("profile-email").textContent = user.email;
    document.getElementById("profile-bio").textContent = user.bio || "Add your bio to personalize research and content outputs.";
    document.getElementById("profile-language").textContent = user.language || "Not set";
    document.getElementById("profile-country").textContent = user.country || "Not set";
  }

  const form = document.getElementById("profile-form");
  if (!form) return;

  const refs = await loadReferenceData();
  const languageSelect = document.getElementById("profile-language-id");
  const countrySelect = document.getElementById("profile-country-id");
  languageSelect.innerHTML = `<option value="">Choose language</option>${refs.languages
    .map((item) => `<option value="${item.id}">${item.name}</option>`)
    .join("")}`;
  countrySelect.innerHTML = `<option value="">Choose country</option>${refs.countries
    .map((item) => `<option value="${item.id}">${item.name}</option>`)
    .join("")}`;

  document.getElementById("profile-bio-input").value = user.bio || "";
  document.getElementById("profile-image-input").value = user.profile_image || "";

  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const payload = {
      bio: document.getElementById("profile-bio-input").value,
      language_id: languageSelect.value ? Number(languageSelect.value) : null,
      country_id: countrySelect.value ? Number(countrySelect.value) : null,
      profile_image: document.getElementById("profile-image-input").value || null,
    };
    await api("/api/user/profile", {
      method: "PUT",
      body: JSON.stringify(payload),
    });
    window.location.href = "/profile";
  });
}

bootProfile().catch(console.error);

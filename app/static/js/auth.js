import { api } from "/static/js/user.js";

const form = document.querySelector("[data-auth-form]");

if (form) {
  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const formData = new FormData(form);
    const payload = Object.fromEntries(formData.entries());
    const endpoint = form.dataset.mode === "signup" ? "/api/auth/signup" : "/api/auth/login";
    const errorNode = document.getElementById("auth-error");
    errorNode.textContent = "";
    try {
      const result = await api(endpoint, {
        method: "POST",
        body: JSON.stringify(payload),
      });
      if (result?.redirect) {
        window.location.href = result.redirect;
      }
    } catch (error) {
      errorNode.textContent = error.message;
    }
  });
}

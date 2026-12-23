const form = document.querySelector("form");
form.elements.token.value = location.hash.slice(1);
const button = form.querySelector("button");
button.textContent = location.pathname.endsWith("/unsubscribe") ? "Unsubscribe" : "Confirm my email";
button.disabled = !form.elements.token.value;

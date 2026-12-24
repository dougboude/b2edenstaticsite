const ticket = window.location.hash.slice(1);
history.replaceState(null, "", location.pathname);
if (ticket) {
  document.forms[0].elements.ticket.value = ticket;
  document.forms[0].submit();
} else {
  document.querySelector("p").textContent = "Your sign-in link is incomplete.";
  const link = document.createElement("a");
  link.href = "/admin/login";
  link.textContent = "Sign in again";
  document.body.append(link);
}

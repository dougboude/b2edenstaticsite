if (document.querySelector(".opening, .shop-guide")) {
  const oldRoutes = document.querySelector(".shop-guide") ? new Map([
    ["#sourdough", "jens-sourdough.html"],
    ["#books", "books-and-a-place-to-read.html"],
  ]) : new Map([
    ["#learn", "learn.html"],
    ["#visit", "visit.html"],
    ["#community", "community.html"],
  ]);
  const forwardBookmark = () => {
    const destination = oldRoutes.get(location.hash);
    if (destination) location.replace(destination);
  };
  forwardBookmark();
  window.addEventListener("hashchange", forwardBookmark);
}

const header = document.querySelector(".site-header");
const menuToggle = document.querySelector(".menu-toggle");
const menuIcon = menuToggle.querySelector("path");
const closedIconPath = menuIcon.getAttribute("d");
const navigation = document.querySelector("#main-navigation");
const mobileLayout = matchMedia("(max-width: 68rem)");
let previousScroll = Math.max(0, window.scrollY);

function setMenuOpen(open) {
  menuIcon.setAttribute("d", open ? "M5 5L23 23 M23 5L5 23" : closedIconPath);
  menuToggle.setAttribute("aria-expanded", String(open));
  navigation.dataset.collapsed = String(!open);
}

function syncNavigation() {
  // Keep Tab order aligned with the visible links at both header widths.
  if (mobileLayout.matches) menuToggle.after(navigation);
  else header.querySelector(".brand").after(navigation);
  menuToggle.hidden = !mobileLayout.matches;
  setMenuOpen(false);
  header.classList.remove("is-hidden");
}

syncNavigation();
mobileLayout.addEventListener("change", syncNavigation);
menuToggle.addEventListener("click", () => {
  setMenuOpen(menuToggle.getAttribute("aria-expanded") !== "true");
});
navigation.addEventListener("click", (event) => {
  if (event.target.closest("a")) setMenuOpen(false);
});
document.addEventListener("pointerdown", (event) => {
  if (!header.contains(event.target)) setMenuOpen(false);
});
header.addEventListener("focusout", (event) => {
  if (event.relatedTarget && !header.contains(event.relatedTarget)) setMenuOpen(false);
});
header.addEventListener("keydown", (event) => {
  if (event.key === "Escape" && menuToggle.getAttribute("aria-expanded") === "true") {
    setMenuOpen(false);
    menuToggle.focus();
  }
});
window.addEventListener("scroll", () => {
  const currentScroll = Math.max(0, window.scrollY);
  if (currentScroll === previousScroll) return;

  const movingDown = currentScroll > previousScroll;
  const menuClosed = menuToggle.getAttribute("aria-expanded") === "false";
  header.classList.toggle("is-hidden", movingDown && menuClosed && currentScroll > header.offsetHeight);
  previousScroll = currentScroll;
}, { passive: true });


document.querySelectorAll("form[data-site-form]").forEach((form) => {
  const status = form.querySelector("[role=status]");
  const button = form.querySelector("button");
  const phone = form.elements.namedItem("phone");
  if (phone) {
    phone.addEventListener("invalid", () => {
      if (phone.validity.patternMismatch) phone.setCustomValidity(phone.title);
    });
    phone.addEventListener("input", () => phone.setCustomValidity(""));
  }
  let submissionId;
  button.disabled = false;
  form.addEventListener("input", () => {
    submissionId = undefined;
    status.textContent = "";
  });
  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    if (button.disabled) return;
    button.disabled = true;
    status.textContent = "Sending…";
    try {
      submissionId ??= crypto.randomUUID();
      const response = await fetch(form.action, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({...Object.fromEntries(new FormData(form)), submissionId})
      });
      const result = await response.json();
      if (response.ok) {
        form.reset();
        submissionId = undefined;
      }
      status.textContent = result.message || "Please try again.";
    } catch {
      status.textContent = "We couldn’t confirm your submission. Please try again.";
    } finally {
      button.disabled = false;
    }
  });
});

const shopPhotos = document.querySelectorAll(".shop-detail img, .shop-guide img:not(.guide-photo)");
if (shopPhotos.length && typeof HTMLDialogElement !== "undefined") {
  const viewer = document.createElement("dialog");
  viewer.className = "photo-viewer";
  viewer.setAttribute("aria-label", "Enlarged shop photo");
  viewer.innerHTML = `
    <div class="photo-controls">
      <button type="button" class="zoom-toggle">Zoom in</button>
      <button type="button" class="photo-close" autofocus>Close</button>
    </div>
    <div class="photo-viewport" tabindex="0" aria-label="Photo area">
      <img alt="" draggable="false">
    </div>`;
  document.body.append(viewer);
  const frame = viewer.querySelector(".photo-viewport");
  const enlarged = frame.querySelector("img");
  const zoom = viewer.querySelector(".zoom-toggle");
  let trigger;
  function setZoom(expanded) {
    frame.classList.toggle("zoomed", expanded);
    zoom.textContent = expanded ? "Zoom out" : "Zoom in";
    frame.scrollTo((frame.scrollWidth - frame.clientWidth) / 2,
      (frame.scrollHeight - frame.clientHeight) / 2);
  }
  zoom.addEventListener("click", () => setZoom(!frame.classList.contains("zoomed")));
  let drag;
  enlarged.addEventListener("pointerdown", event => {
    if (!event.isPrimary || event.button !== 0) return;
    if (!frame.classList.contains("zoomed")) return;
    drag = {id: event.pointerId, x: event.clientX, y: event.clientY,
      left: frame.scrollLeft, top: frame.scrollTop};
    enlarged.setPointerCapture(event.pointerId);
    frame.classList.add("dragging");
  });
  enlarged.addEventListener("pointermove", event => {
    if (!drag || drag.id !== event.pointerId) return;
    const dx = event.clientX - drag.x;
    const dy = event.clientY - drag.y;
    frame.scrollTo(drag.left - dx, drag.top - dy);
  });
  enlarged.addEventListener("lostpointercapture", () => {
    drag = null;
    frame.classList.remove("dragging");
  });
  enlarged.addEventListener("click", () => {
    if (!frame.classList.contains("zoomed")) setZoom(true);
  });
  viewer.querySelector(".photo-close").addEventListener("click", () => viewer.close());
  viewer.addEventListener("close", () => {
    document.documentElement.classList.remove("photo-open");
    trigger.focus({preventScroll: true});
  });
  for (const photo of shopPhotos) {
    let control = photo.closest("a");
    if (!control) {
      control = document.createElement("button");
      control.type = "button";
      control.className = "photo-trigger";
      photo.replaceWith(control);
      control.append(photo);
    }
    control.setAttribute("aria-label", "Enlarge photo: " + photo.alt);
    control.setAttribute("aria-haspopup", "dialog");
    control.addEventListener("click", event => {
      event.preventDefault();
      trigger = control;
      enlarged.style.setProperty("--photo-ratio", photo.naturalWidth / photo.naturalHeight);
      enlarged.alt = photo.alt;
      enlarged.src = photo.currentSrc || photo.src;
      setZoom(false);
      viewer.showModal();
      document.documentElement.classList.add("photo-open");
    });
  }
}

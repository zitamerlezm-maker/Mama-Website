// Priska Jessberger – kleine, unaufdringliche Interaktionen (kein Tracking, keine Cookies)
(function () {
  document.documentElement.classList.remove("no-js");

  // Mobile Navigation
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("main-nav");
  if (toggle && nav) {
    var setOpen = function (open) {
      toggle.setAttribute("aria-expanded", String(open));
      toggle.querySelector(".nav-toggle-label").textContent = open ? toggle.dataset.labelClose : toggle.dataset.labelOpen;
      nav.classList.toggle("is-open", open);
      document.body.classList.toggle("nav-open", open);
    };
    toggle.addEventListener("click", function () {
      setOpen(toggle.getAttribute("aria-expanded") !== "true");
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("is-open")) { setOpen(false); toggle.focus(); }
    });
    nav.addEventListener("click", function (e) { if (e.target.closest("a")) setOpen(false); });
  }

  // Header-Linie beim Scrollen
  var header = document.querySelector(".site-header");
  if (header) {
    var onScroll = function () { header.classList.toggle("is-scrolled", window.scrollY > 8); };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  // Sanftes Einblenden beim Scrollen
  var items = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) { entry.target.classList.add("is-visible"); io.unobserve(entry.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add("is-visible"); });
  }

  // Sprachschalter: Knopf gleitet zur anderen Sprache, dann Seitenwechsel
  var sw = document.querySelector(".lang-switch");
  if (sw) {
    var still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    sw.addEventListener("click", function (e) {
      var a = e.target.closest("a");
      if (!a || a.hasAttribute("aria-current") || e.metaKey || e.ctrlKey || e.shiftKey || still) return;
      e.preventDefault();
      sw.querySelector("[aria-current]").removeAttribute("aria-current");
      a.setAttribute("aria-current", "true");
      sw.dataset.active = a.dataset.lang;
      setTimeout(function () { window.location.href = a.href; }, 220);
    });
  }

  // Jahr im Footer
  var y = document.getElementById("year");
  if (y) y.textContent = new Date().getFullYear();
})();

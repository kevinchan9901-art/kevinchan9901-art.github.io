(() => {
  // Legacy homepage ?lang=en → /en/ (hash preserved). Harmless on other paths.
  try {
    const u = new URL(location.href);
    if (u.searchParams.get("lang") === "en") {
      const p = u.pathname;
      if (p === "/" || p === "/index.html" || p === "") {
        location.replace("/en/" + u.hash);
        return;
      }
    }
  } catch (e) {}

  // Remember last homepage language so privacy/terms can follow it.
  try {
    if (location.pathname === "/en/" || location.pathname === "/en") {
      localStorage.setItem("hipi-lang", "en");
    } else if (location.pathname === "/" || location.pathname === "/index.html") {
      localStorage.setItem("hipi-lang", "zh");
    }
  } catch (e) {}

  // Keep the current section hash on the 中文 | EN links.
  const applyLangHash = () => {
    document.querySelectorAll(".lang-switch a[href]").forEach((a) => {
      try {
        const u = new URL(a.getAttribute("href"), location.origin);
        a.href = u.pathname + u.search + (location.hash || "");
      } catch (e) {}
    });
  };
  applyLangHash();
  window.addEventListener("hashchange", applyLangHash);

  // Privacy/terms still use bilingual markup and [data-set-lang] buttons.
  const STORAGE_KEY = "hipi-lang";
  const SITE = "https://hipigomall.com";
  const meta = {
    zh: { title: document.title, desc: (document.querySelector('meta[name="description"]') || {}).content },
    en: {
      title: document.body.dataset.titleEn || "HIPI GOMALL | TikTok live commerce and CMLink connectivity in Malaysia",
      desc: document.body.dataset.descEn || "HIPI GOMALL SDN. BHD. (Company No. 202301025435) is an official TikTok Shop partner (MCN, TSP, TAP) in Kuala Lumpur and an authorized agent for China Mobile CMLink SIM cards in Malaysia.",
    },
  };
  const current = () => {
    const ui = (document.documentElement.getAttribute("data-ui-lang") || "").toLowerCase();
    if (ui === "en" || ui === "zh") return ui;
    return (document.documentElement.lang || "").toLowerCase().startsWith("en") ? "en" : "zh";
  };
  const setAttr = (sel, attr, val) => { const el = document.querySelector(sel); if (el && val) el.setAttribute(attr, val); };

  function applyLang(lang, persist) {
    const l = lang === "en" ? "en" : "zh";
    document.documentElement.lang = l === "en" ? "en" : "zh-CN";
    document.documentElement.setAttribute("data-ui-lang", l);
    document.title = meta[l].title;
    setAttr('meta[name="description"]', "content", meta[l].desc);
    setAttr('meta[property="og:title"]', "content", meta[l].title);
    setAttr('meta[property="og:description"]', "content", meta[l].desc);
    const path = location.pathname;
    const url = l === "en" ? SITE + path + "?lang=en" : SITE + path;
    setAttr('link[rel="canonical"]', "href", url);
    setAttr('meta[property="og:url"]', "content", url);
    document.querySelectorAll("[data-set-lang]").forEach((btn) => {
      const on = btn.getAttribute("data-set-lang") === l;
      btn.setAttribute("aria-pressed", on ? "true" : "false");
      btn.classList.toggle("is-active", on);
    });
    if (persist) {
      try { localStorage.setItem(STORAGE_KEY, l); } catch (e) {}
      try {
        const u = new URL(location.href);
        if (l === "en") u.searchParams.set("lang", "en"); else u.searchParams.delete("lang");
        history.replaceState(null, "", u.pathname + u.search + u.hash);
      } catch (e) {}
    }
  }

  if (document.querySelector("[data-set-lang]")) {
    applyLang(current(), false);
    document.querySelectorAll("[data-set-lang]").forEach((btn) =>
      btn.addEventListener("click", () => applyLang(btn.getAttribute("data-set-lang"), true)));

    // From an English legal page, send home links to /en/ (not /?lang=en).
    document.addEventListener("click", (e) => {
      const a = e.target.closest && e.target.closest('a[href^="/"]');
      if (!a || current() !== "en") return;
      try {
        const u = new URL(a.href, location.origin);
        if (u.origin !== location.origin) return;
        if (u.pathname === "/" || u.pathname === "/index.html") {
          a.href = "/en/" + u.hash;
          return;
        }
        if (!u.searchParams.has("lang")) {
          u.searchParams.set("lang", "en");
          a.href = u.pathname + u.search + u.hash;
        }
      } catch (err) {}
    });
  }

  const header = document.querySelector(".site-header");
  const menuBtn = document.querySelector(".menu-toggle");
  const nav = document.querySelector("#site-nav");
  function setMenu(open) {
    document.body.classList.toggle("nav-open", open);
    if (!menuBtn) return;
    menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
    const label = menuBtn.getAttribute(open ? "data-label-close" : "data-label-open");
    if (label) menuBtn.setAttribute("aria-label", label);
  }
  if (menuBtn) menuBtn.addEventListener("click", () => setMenu(!document.body.classList.contains("nav-open")));
  if (nav) nav.querySelectorAll("a").forEach((a) => a.addEventListener("click", () => setMenu(false)));
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") setMenu(false); });
  const onScroll = () => header && header.classList.toggle("is-scrolled", window.scrollY > 8);
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });
})();

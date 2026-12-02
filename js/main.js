(() => {
  const STORAGE_KEY = "hipi-lang";
  const SITE = "https://hipigomall.com";
  const meta = {
    zh: { title: document.title, desc: (document.querySelector('meta[name="description"]') || {}).content },
    en: {
      title: document.body.dataset.titleEn || "HIPI GOMALL | TikTok live commerce and CMLink connectivity in Malaysia",
      desc: document.body.dataset.descEn || "HIPI GOMALL SDN. BHD. (Company No. 202301025435) is an official TikTok Shop partner (MCN, TSP, TAP) in Kuala Lumpur and an authorized agent for China Mobile CMLink SIM cards in Malaysia.",
    },
  };
  const current = () => (document.documentElement.lang || "").toLowerCase().startsWith("en") ? "en" : "zh";
  const setAttr = (sel, attr, val) => { const el = document.querySelector(sel); if (el && val) el.setAttribute(attr, val); };

  function applyLang(lang, persist) {
    const l = lang === "en" ? "en" : "zh";
    document.documentElement.lang = l === "en" ? "en" : "zh-CN";
    document.title = meta[l].title;
    setAttr('meta[name="description"]', "content", meta[l].desc);
    setAttr('meta[property="og:title"]', "content", meta[l].title);
    setAttr('meta[property="og:description"]', "content", meta[l].desc);
    const base = SITE + location.pathname;
    const url = l === "en" ? base + "?lang=en" : base;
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
  applyLang(current(), false);
  document.querySelectorAll("[data-set-lang]").forEach((btn) =>
    btn.addEventListener("click", () => applyLang(btn.getAttribute("data-set-lang"), true)));

  // Keep ?lang=en on internal page links
  document.addEventListener("click", (e) => {
    const a = e.target.closest && e.target.closest('a[href^="/"]');
    if (!a || current() !== "en") return;
    const u = new URL(a.href);
    if (u.origin === location.origin && !u.searchParams.has("lang")) { u.searchParams.set("lang", "en"); a.href = u.pathname + u.search + u.hash; }
  });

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

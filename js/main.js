(() => {
  const STORAGE_KEY = "hipi-lang";

  const titles = {
    zh: "HIPI GOMALL SDN BHD｜TikTok 直播电商与 CMLink 授权代理",
    en: "HIPI GOMALL SDN BHD | TikTok live commerce and authorized CMLink agent",
  };

  const descriptions = {
    zh: "HIPI GOMALL SDN BHD 是马来西亚公司，TikTok Shop 官方 MCN、TSP、TAP 合作机构，同时是中国移动 CMLink 马来西亚电话卡授权代理。",
    en: "HIPI GOMALL SDN BHD is a Malaysia-based company. We are an official TikTok Shop MCN, TSP and TAP partner, and an authorized agent for China Mobile CMLink Malaysia SIM cards.",
  };

  function currentLang() {
    const lang = document.documentElement.lang;
    return lang && lang.toLowerCase().startsWith("en") ? "en" : "zh";
  }

  function applyLang(lang, persist) {
    const resolved = lang === "en" ? "en" : "zh";
    document.documentElement.lang = resolved === "en" ? "en" : "zh-CN";
    document.title = titles[resolved];
    const meta = document.querySelector('meta[name="description"]');
    if (meta) meta.setAttribute("content", descriptions[resolved]);
    document.querySelectorAll("[data-set-lang]").forEach((btn) => {
      const active = btn.getAttribute("data-set-lang") === resolved;
      btn.setAttribute("aria-pressed", active ? "true" : "false");
      btn.classList.toggle("is-active", active);
    });
    if (persist) {
      try {
        localStorage.setItem(STORAGE_KEY, resolved);
      } catch (err) {
        /* ignore */
      }
    }
  }

  applyLang(currentLang(), false);

  document.querySelectorAll("[data-set-lang]").forEach((btn) => {
    btn.addEventListener("click", () => applyLang(btn.getAttribute("data-set-lang"), true));
  });

  const header = document.querySelector(".site-header");
  const menuBtn = document.querySelector(".menu-toggle");
  const nav = document.querySelector("#site-nav");

  function setMenu(open) {
    document.body.classList.toggle("nav-open", open);
    if (menuBtn) {
      menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
      const label = open
        ? menuBtn.getAttribute("data-label-close")
        : menuBtn.getAttribute("data-label-open");
      if (label) menuBtn.setAttribute("aria-label", label);
    }
  }

  if (menuBtn) {
    menuBtn.addEventListener("click", () => {
      setMenu(!document.body.classList.contains("nav-open"));
    });
  }

  if (nav) {
    nav.querySelectorAll("a").forEach((link) => {
      link.addEventListener("click", () => setMenu(false));
    });
  }

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") setMenu(false);
  });

  const onScroll = () => {
    if (header) header.classList.toggle("is-scrolled", window.scrollY > 8);
  };
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });
})();

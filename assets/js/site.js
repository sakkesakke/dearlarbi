/* Dear Larbi — site behaviour. No dependencies. */
(() => {
  "use strict";

  const SUPABASE_URL = "https://zslzbfbqrtfpvgbjhssd.supabase.co";
  const SUPABASE_KEY = "sb_publishable_90hLwzv3xb0aZmPtaHKZag_1hKkG0EN"; // public, insert-only RPC
  const LANGS = ["en", "nl", "fr", "ar"];
  const RTL = new Set(["ar"]);
  const I18N = window.DL_I18N || {};

  const EN_MESSAGES = {
    "join.ok": "Thank you. We'll write as soon as your place is ready.",
    "join.err.email": "Please enter a valid email address.",
    "join.err.consent": "Please tick the box to continue.",
    "join.err.busy": "It's busy right now. Please try again in a minute.",
    "join.err.net": "Something went wrong. Please try again later or email hello@dearlarbi.com.",
    "join.sending": "One moment…"
  };

  const store = {
    get(k) { try { return localStorage.getItem(k); } catch { return null; } },
    set(k, v) { try { localStorage.setItem(k, v); } catch { /* private mode */ } }
  };

  /* ---------- Language ---------- */
  const originals = new Map();
  const originalTitle = document.title;
  const metaDesc = document.querySelector('meta[name="description"]');
  const originalDesc = metaDesc ? metaDesc.content : "";
  let current = "en";

  document.querySelectorAll("[data-i18n]").forEach((el) => originals.set(el, el.textContent));
  document.querySelectorAll("[data-i18n-aria]").forEach((el) => originals.set(el.getAttribute("data-i18n-aria") + "@aria", el.getAttribute("aria-label")));

  function t(key) {
    const dict = I18N[current];
    if (dict && dict[key]) return dict[key];
    return EN_MESSAGES[key] || "";
  }

  function pickLanguage() {
    const fromUrl = new URLSearchParams(location.search).get("lang");
    if (LANGS.includes(fromUrl)) return fromUrl;
    const saved = store.get("dl-lang");
    if (LANGS.includes(saved)) return saved;
    for (const l of navigator.languages || [navigator.language || "en"]) {
      const base = String(l).slice(0, 2).toLowerCase();
      if (LANGS.includes(base)) return base;
    }
    return "en";
  }

  function applyLanguage(lang) {
    current = LANGS.includes(lang) ? lang : "en";
    const dict = current === "en" ? null : I18N[current] || {};
    document.documentElement.lang = current;
    document.documentElement.dir = RTL.has(current) ? "rtl" : "ltr";

    document.querySelectorAll("[data-i18n]").forEach((el) => {
      const key = el.getAttribute("data-i18n");
      el.textContent = (dict && dict[key]) || originals.get(el);
    });
    document.querySelectorAll("[data-i18n-aria]").forEach((el) => {
      const key = el.getAttribute("data-i18n-aria");
      el.setAttribute("aria-label", (dict && dict[key]) || originals.get(key + "@aria"));
    });

    if (document.getElementById("hero-title")) {
      const meta = (I18N.meta || {})[current];
      document.title = meta ? meta.title : originalTitle;
      if (metaDesc) metaDesc.content = meta ? meta.desc : originalDesc;
    }

    const select = document.getElementById("lang");
    if (select) select.value = current;
    renderClock();
  }

  /* ---------- Live phone mock (date, part of day, sun position) ---------- */
  const PARTS = {
    en: ["night", "morning", "afternoon", "evening"],
    nl: ["nacht", "ochtend", "middag", "avond"],
    fr: ["nuit", "matin", "après-midi", "soir"],
    ar: ["ليل", "صباح", "ظهيرة", "مساء"]
  };
  const LOCALE = { en: "en-GB", nl: "nl-BE", fr: "fr-BE", ar: "ar-MA" };

  function renderClock() {
    const now = new Date();
    const h = now.getHours();
    const part = h < 6 ? 0 : h < 12 ? 1 : h < 18 ? 2 : h < 22 ? 3 : 0;
    const loc = LOCALE[current];
    const weekday = now.toLocaleDateString(loc, { weekday: "long" });
    const date = now.toLocaleDateString(loc, { day: "numeric", month: "long" });
    const time = now.toLocaleTimeString(loc, { hour: "2-digit", minute: "2-digit" });

    let label;
    if (current === "ar") label = `${PARTS.ar[part]} ${weekday}`;
    else if (current === "en") label = `${weekday} ${PARTS.en[part]}`;
    else if (current === "fr") label = `${weekday} ${PARTS.fr[part]}`;
    else label = `${weekday}${PARTS.nl[part]}`;
    label = label.charAt(0).toLocaleUpperCase(loc) + label.slice(1);

    const set = (key, value) => {
      const el = document.querySelector(`[data-i18n="${key}"]`);
      if (el) el.textContent = value;
    };
    set("mock.morning", label);
    set("mock.date", `${date} · ${time}`);
    const top = document.querySelector(".s-top b");
    if (top) top.textContent = time;

    // Sun travels along the arc from 6:00 to 22:00.
    const p = Math.min(1, Math.max(0, (h + now.getMinutes() / 60 - 6) / 16));
    const angle = Math.PI * (1 - p);
    const x = 150 + 130 * Math.cos(angle);
    const y = 140 - 130 * Math.sin(angle);
    const svg = document.querySelector(".s-clock svg");
    if (!svg) return;
    const [, progress, sun, glow] = svg.children;
    progress.setAttribute("d", `M20 140 A130 130 0 0 1 ${x.toFixed(1)} ${y.toFixed(1)}`);
    for (const c of [sun, glow]) { c.setAttribute("cx", x.toFixed(1)); c.setAttribute("cy", y.toFixed(1)); }
    const night = part === 0;
    const color = night ? "#8fb0ef" : "#f2c230";
    progress.setAttribute("stroke", color);
    sun.setAttribute("fill", color);
    glow.setAttribute("fill", color);
  }

  /* ---------- Header shadow on scroll ---------- */
  function watchHeader() {
    const header = document.querySelector(".site-header");
    if (!header) return;
    const onScroll = () => header.classList.toggle("scrolled", window.scrollY > 8);
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  /* ---------- Gentle reveal ---------- */
  function reveal() {
    const items = document.querySelectorAll(".feature, .panel, .line, .principles li, .letter-card");
    if (!("IntersectionObserver" in window) || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const io = new IntersectionObserver((entries) => {
      for (const e of entries) if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
    }, { rootMargin: "0px 0px -8% 0px" });
    items.forEach((el) => {
      if (el.getBoundingClientRect().top < window.innerHeight) return; // already visible: no flash
      el.classList.add("reveal");
      io.observe(el);
    });
  }

  /* ---------- Early-access form ---------- */
  function setupForm() {
    const form = document.getElementById("join-form");
    if (!form) return;
    const status = document.getElementById("join-status");
    const button = form.querySelector('button[type="submit"]');
    const say = (key, ok) => {
      status.textContent = t(key);
      status.className = "status " + (ok ? "ok" : "err");
    };

    form.addEventListener("submit", async (event) => {
      event.preventDefault();
      if (form.website.value) return; // bot trap
      const email = form.email.value.trim();
      if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email) || email.length > 254) { say("join.err.email"); form.email.focus(); return; }
      if (!form.consent.checked) { say("join.err.consent"); form.consent.focus(); return; }

      button.disabled = true;
      status.className = "status";
      status.textContent = t("join.sending");
      try {
        const res = await fetch(`${SUPABASE_URL}/rest/v1/rpc/dl_join`, {
          method: "POST",
          headers: { "Content-Type": "application/json", apikey: SUPABASE_KEY },
          body: JSON.stringify({ p_email: email, p_role: form.role.value, p_lang: current, p_consent: true })
        });
        const result = res.ok ? await res.json() : null;
        if (result === "ok") { say("join.ok", true); form.reset(); }
        else if (result === "invalid_email") say("join.err.email");
        else if (result === "busy") say("join.err.busy");
        else say("join.err.net");
      } catch {
        say("join.err.net");
      } finally {
        button.disabled = false;
      }
    });
  }

  /* ---------- Start ---------- */
  applyLanguage(pickLanguage());
  document.getElementById("lang")?.addEventListener("change", (e) => {
    store.set("dl-lang", e.target.value);
    applyLanguage(e.target.value);
  });
  watchHeader();
  reveal();
  setupForm();
  setInterval(renderClock, 60_000);
})();

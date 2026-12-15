/* Dear Larbi — site behaviour. No dependencies. */
(() => {
  "use strict";

  const SUPABASE_URL = "https://zslzbfbqrtfpvgbjhssd.supabase.co";
  const SUPABASE_KEY = "sb_publishable_90hLwzv3xb0aZmPtaHKZag_1hKkG0EN"; // public, insert-only RPC
  const LANGS = ["en", "nl", "fr", "ar"];
  const RTL = new Set(["ar"]);
  const I18N = window.DL_I18N || {};

  const EN_MESSAGES = {
    "join.ok": "Thank you. We'll let you know when there's news.",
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

  /* ---------- Language ----------
     Each language is its own static page (/, /nl/, /fr/, /ar/) for search engines.
     The page language comes from <html lang>; the switcher navigates between pages. */
  let current = LANGS.includes(document.documentElement.lang) ? document.documentElement.lang : "en";

  function t(key) {
    const dict = I18N[current];
    if (dict && dict[key]) return dict[key];
    return EN_MESSAGES[key] || "";
  }

  function hrefFor(lang) {
    const opt = document.querySelector(`#lang option[value="${lang}"]`);
    return opt ? opt.dataset.href : null;
  }

  function go(lang) {
    const href = hrefFor(lang);
    if (href && lang !== current) location.assign(href + location.hash);
  }

  // Old links like ?lang=nl, and a first visit from a Dutch/French/Arabic browser, go to the right page.
  function routeVisitor() {
    const fromUrl = new URLSearchParams(location.search).get("lang");
    if (LANGS.includes(fromUrl)) { store.set("dl-lang", fromUrl); if (fromUrl !== current) { location.replace(hrefFor(fromUrl) + location.hash); return true; } return false; }
    if (current !== "en" || store.get("dl-lang") || /bot|crawl|spider|slurp|lighthouse/i.test(navigator.userAgent)) return false;
    for (const l of navigator.languages || [navigator.language || "en"]) {
      const base = String(l).slice(0, 2).toLowerCase();
      if (base === "en") return false;
      if (LANGS.includes(base)) { location.replace(hrefFor(base) + location.hash); return true; }
    }
    return false;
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
    requestAnimationFrame(onScroll); // first read after the initial DOM writes, not in the middle of them
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  /* ---------- Gentle reveal ---------- */
  function reveal() {
    if (matchMedia("(max-width: 760px)").matches) return;
    const items = document.querySelectorAll(".feature, .panel, .line, .principles li, .letter-card");
    if (!("IntersectionObserver" in window) || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const io = new IntersectionObserver((entries) => {
      for (const e of entries) if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
    }, { rootMargin: "0px 0px -8% 0px" });
    // Measure everything first, then change classes: avoids a forced layout per element.
    const below = [...items].filter((el) => el.getBoundingClientRect().top >= window.innerHeight); // visible ones: no flash
    below.forEach((el) => { el.classList.add("reveal"); io.observe(el); });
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
  if (routeVisitor()) return;
  // Carry the current page language into first-time setup, including new tabs.
  document.querySelectorAll('a[href="/app/"]').forEach(link => {
    link.search = '?lang=' + current;
  });
  const select = document.getElementById("lang");
  if (select) {
    select.value = current;
    select.addEventListener("change", (e) => { store.set("dl-lang", e.target.value); go(e.target.value); });
  }
  renderClock();
  watchHeader();
  requestAnimationFrame(reveal); // measure after the first layout, not in the middle of the clock render
  setupForm();
  document.querySelector("[data-print]")?.addEventListener("click", () => window.print());
  setInterval(renderClock, 60_000);
})();

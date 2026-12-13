/* Dear Larbi — web/PWA layer for /app/.
   The app core (index.html) is the same code as the Claude version. This file:
   - registers the service worker (offline + installable),
   - asks the browser to keep the data (persistent storage),
   - hides features that need the Claude runtime (AI help, family sharing) on the web,
   - adds backup / restore of the data on this device,
   - shows an "install" button where the browser supports it. */
(() => {
  "use strict";
  const $ = (id) => document.getElementById(id);
  const WEB = typeof window.claude === "undefined";
  const KEY = "vmn-v2";

  if ("serviceWorker" in navigator) {
    addEventListener("load", () => navigator.serviceWorker.register("sw.js", {updateViaCache:"none"}).catch(() => {}));
  }
  if (navigator.storage && navigator.storage.persist) navigator.storage.persist().catch(() => {});

  if (!WEB) return;

  /* ---------- Features that need the Claude runtime ---------- */
  const hide = (el) => { if (el) el.hidden = true; };
  hide($("aiAsk") && $("aiAsk").closest(".card"));
  hide($("aiSum") && $("aiSum").closest(".card"));

  // Family language: only the languages with a built-in translation (no AI on the web).
  const UI_LANGS = ["nl", "fr", "en", "de", "es", "tr", "ar"];
  const fl = $("sFLang");
  const trimLangs = () => [...fl.options].forEach((o) => { if (!UI_LANGS.includes(o.value)) o.remove(); });
  if (fl) {
    trimLangs();
    new MutationObserver(trimLangs).observe(fl, { childList: true }); // the app refills the list when Settings opens
  }

  // Sharing: explain clearly instead of a Claude-specific message.
  const join = $("joinBtn");
  hide(join);
  const note = "Alles staat veilig op dit toestel. Samen delen met de familie komt binnenkort. Maak intussen af en toe een back-up (Meer → Back-up).";
  const setNote = () => { const e = $("syncState"); if (e && e.textContent !== note) e.textContent = note; };
  setNote();
  setTimeout(setNote, 400);
  setTimeout(setNote, 1500);

  /* ---------- Backup and restore ---------- */
  const reset = $("reset");
  if (reset) {
    const card = document.createElement("div");
    card.className = "card";
    card.id = "backupCard";
    const title = document.createElement("b");
    title.textContent = "Back-up van je gegevens";
    const p = document.createElement("p");
    p.className = "mut";
    p.textContent = "Alles wat je invult, staat alleen op dit toestel. Bewaar af en toe een back-up, bijvoorbeeld in je mail of cloud. Met dat bestand zet je alles terug op een nieuw toestel.";
    const row = document.createElement("div");
    row.className = "row";
    const save = document.createElement("button");
    save.textContent = "Back-up bewaren";
    const restoreBtn = document.createElement("button");
    restoreBtn.className = "ghost";
    restoreBtn.textContent = "Back-up terugzetten";
    const file = document.createElement("input");
    file.type = "file";
    file.accept = "application/json,.json";
    file.hidden = true;
    row.append(save, restoreBtn, file);
    card.append(title, p, row);
    reset.closest(".card").before(card);

    save.onclick = () => {
      const data = {};
      for (let i = 0; i < localStorage.length; i++) {
        const k = localStorage.key(i);
        if (k && k.startsWith("vmn-")) data[k] = localStorage.getItem(k);
      }
      const blob = new Blob([JSON.stringify({ app: "dearlarbi", v: 1, at: new Date().toISOString(), data })], { type: "application/json" });
      const a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = "dear-larbi-backup-" + new Date().toISOString().slice(0, 10) + ".json";
      document.body.appendChild(a);
      a.click();
      setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 1000);
    };
    restoreBtn.onclick = () => file.click();
    file.onchange = async () => {
      const f = file.files && file.files[0];
      if (!f) return;
      try {
        const obj = JSON.parse(await f.text());
        if (!obj || obj.app !== "dearlarbi" || !obj.data || typeof obj.data[KEY] !== "string") throw new Error("bad");
        JSON.parse(obj.data[KEY]);
        if (!window.confirm("De back-up vervangt alle gegevens op dit toestel. Doorgaan?")) return;
        Object.keys(obj.data).forEach((k) => { if (k.startsWith("vmn-")) localStorage.setItem(k, obj.data[k]); });
        location.reload();
      } catch {
        window.alert("Dit bestand is geen geldige Dear Larbi-back-up.");
      } finally {
        file.value = "";
      }
    };
  }

  /* ---------- Install button (Android, Chrome, Edge) ---------- */
  let deferred = null;
  addEventListener("beforeinstallprompt", (e) => {
    e.preventDefault();
    deferred = e;
    const chip = $("chip");
    if (!chip || $("installBtn")) return;
    const b = document.createElement("button");
    b.id = "installBtn";
    b.className = "chip";
    b.type = "button";
    b.textContent = "Installeer";
    b.onclick = async () => {
      if (!deferred) return;
      deferred.prompt();
      await deferred.userChoice.catch(() => {});
      deferred = null;
      b.remove();
    };
    b.style.marginLeft = "auto";
    chip.style.marginLeft = "8px";
    chip.before(b);
  });
})();

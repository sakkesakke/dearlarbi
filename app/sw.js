/* Dear Larbi app — service worker. Offline-first for the app shell, network-first for the page itself. */
const VERSION = "dl-app-v1";
const SHELL = [
  "./",
  "./index.html",
  "./web.js",
  "./qrcode.min.js",
  "./manifest.webmanifest",
  "/assets/fonts/atkinson-hyperlegible-latin-400-normal.woff2",
  "/assets/fonts/atkinson-hyperlegible-latin-700-normal.woff2",
  "/assets/brand/icon-192.png",
  "/assets/brand/apple-touch-icon.png",
  "/assets/brand/favicon.svg"
];

self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(VERSION).then((c) => c.addAll(SHELL)).then(() => self.skipWaiting()));
});

self.addEventListener("activate", (e) => {
  e.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k.startsWith("dl-app-") && k !== VERSION).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (e) => {
  const req = e.request;
  if (req.method !== "GET" || new URL(req.url).origin !== location.origin) return;
  if (req.mode === "navigate") {
    // Page: try the network for the newest version, fall back to the cached app.
    e.respondWith(
      fetch(req)
        .then((res) => { const copy = res.clone(); caches.open(VERSION).then((c) => c.put("./index.html", copy)); return res; })
        .catch(() => caches.match("./index.html"))
    );
    return;
  }
  e.respondWith(
    caches.match(req).then((hit) => hit || fetch(req).then((res) => {
      if (res.ok) { const copy = res.clone(); caches.open(VERSION).then((c) => c.put(req, copy)); }
      return res;
    }))
  );
});

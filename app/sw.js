// Cache a complete version together. Keep the previous version if installation fails.
const VERSION = "dl-app-v2";
const CORE = ["./index.html", "./care.js", "./web.js", "./qrcode.min.js", "./manifest.webmanifest"];
const OPTIONAL = [
  "/assets/fonts/atkinson-hyperlegible-latin-400-normal.woff2",
  "/assets/fonts/atkinson-hyperlegible-latin-700-normal.woff2",
  "/assets/brand/icon-192.png", "/assets/brand/apple-touch-icon.png", "/assets/brand/favicon.svg"
];
const address = path => new URL(path, self.location.href).href;
const files = new Set([...CORE,...OPTIONAL].map(address));

self.addEventListener("install", event => {
  event.waitUntil((async () => {
    const cache = await caches.open(VERSION);
    await cache.addAll(CORE.map(path => new Request(address(path), {cache:"reload"})));
    await Promise.allSettled(OPTIONAL.map(path => cache.add(path)));
    await self.skipWaiting();
  })());
});
self.addEventListener("activate", event => {
  event.waitUntil((async () => {
    const old = (await caches.keys()).filter(k => k.startsWith("dl-app-") && k !== VERSION);
    await Promise.all(old.map(k => caches.delete(k)));
    await self.clients.claim();
  })());
});
self.addEventListener("fetch", event => {
  const request = event.request;
  const url = new URL(request.url);
  if (request.method !== "GET" || url.origin !== self.location.origin) return;
  const page = request.mode === "navigate" && [address("./"),address("./index.html")].includes(url.origin + url.pathname);
  if (!page && !files.has(url.href)) return;
  event.respondWith((async () => {
    const cache = await caches.open(VERSION);
    const key = page ? address("./index.html") : request;
    const cached = await cache.match(key);
    if (cached && !page) return cached;
    try {
      const response = await fetch(request);
      if (!response.ok || response.redirected) return cached || response;
      if (!page || response.headers.get("content-type")?.includes("text/html")) {
        await cache.put(key,response.clone()).catch(()=>{});
      }
      return response;
    } catch (error) {
      if (cached) return cached;
      throw error;
    }
  })());
});

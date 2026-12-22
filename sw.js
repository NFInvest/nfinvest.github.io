// Primero red, y si no hay internet, lo último guardado.
const C = "nf-v1";
self.addEventListener("install", e => self.skipWaiting());
self.addEventListener("fetch", e => {
  if (e.request.method !== "GET") return;
  e.respondWith(fetch(e.request).then(r => {
    const c2 = r.clone(); caches.open(C).then(c => c.put(e.request, c2)); return r;
  }).catch(() => caches.match(e.request)));
});

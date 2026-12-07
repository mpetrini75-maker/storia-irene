const CACHE = 'storia-irene-v4';

const ASSETS = [
  './augusto-severi.html',
  './piano-storia.html',
  './schemi/schema-augusto-severi.pdf',
  './schemi/mappa-augusto-severi.pdf',
  './img/pax-domus.jpg',
  './img/pax-impero.jpg',
  './img/pax-insula.jpg',
  './img/pax-mietitrice.jpg',
  './pax-romana.html',
  './pax-romana-allenamento.html',
  './',
  './alert.js',
  './allenamento.js',
  './app.js',
  './cesare-allenamento.html',
  './cesare.html',
  './icon-180.png',
  './icon-192.png',
  './icon-512.png',
  './img/cesare-gallia.jpg',
  './img/cesare-imperator.jpg',
  './img/cesare-statua.jpg',
  './index.html',
  './manifest.json',
  './presentazione-cesare.html',
  './prova-interrogazione.html',
  './style.css',
];

// Installazione: pre-carica tutte le pagine locali
self.addEventListener('install', e => {
  e.waitUntil(
    caches.open(CACHE).then(cache => cache.addAll(ASSETS))
  );
  self.skipWaiting();
});

// Attivazione: elimina le cache vecchie
self.addEventListener('activate', e => {
  e.waitUntil(
    caches.keys().then(keys =>
      Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k)))
    )
  );
  self.clients.claim();
});

// Fetch: cache-first per i font Google, network-first per le pagine HTML,
// stale-while-revalidate per il resto.
self.addEventListener('fetch', e => {
  const url = new URL(e.request.url);

  // Font Google: cache-first (raramente cambiano)
  if (url.hostname === 'fonts.googleapis.com' || url.hostname === 'fonts.gstatic.com') {
    e.respondWith(
      caches.open(CACHE).then(cache =>
        cache.match(e.request).then(cached => {
          const network = fetch(e.request).then(res => {
            cache.put(e.request, res.clone());
            return res;
          });
          return cached || network;
        })
      )
    );
    return;
  }

  // Pagine HTML: network-first → prende sempre l'ultima versione se online,
  // ricade sulla cache solo offline. Evita di servire codice vecchio.
  const isHTML = e.request.mode === "navigate" || url.pathname.endsWith(".html") || url.pathname.endsWith("/");
  if (url.origin === self.location.origin && isHTML) {
    e.respondWith(
      caches.open(CACHE).then(cache =>
        fetch(e.request).then(res => {
          cache.put(e.request, res.clone());
          return res;
        }).catch(() => cache.match(e.request))
      )
    );
    return;
  }

  // Altre risorse locali (immagini, css, js): stale-while-revalidate
  if (url.origin === self.location.origin) {
    e.respondWith(
      caches.open(CACHE).then(cache =>
        cache.match(e.request).then(cached => {
          const network = fetch(e.request).then(res => {
            cache.put(e.request, res.clone());
            return res;
          }).catch(() => {});
          return cached || network;
        })
      )
    );
  }
});

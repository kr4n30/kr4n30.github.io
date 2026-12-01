/*
 * Service worker de «autodestrucción». La web antigua (kR4N30 Toolbox) registraba
 * /sw.js con caché stale-while-revalidate. Cuando un navegador con ese SW busca
 * actualizaciones, recibe este archivo: borra todas las cachés, se da de baja y
 * recarga las pestañas abiertas para que muestren la web nueva.
 * La web nueva NO registra ningún service worker.
 */
self.addEventListener('install', function () {
  self.skipWaiting();
});

self.addEventListener('activate', function (event) {
  event.waitUntil(
    caches
      .keys()
      .then(function (keys) {
        return Promise.all(
          keys.map(function (key) {
            return caches.delete(key);
          }),
        );
      })
      .then(function () {
        return self.registration.unregister();
      })
      .then(function () {
        return self.clients.claim().catch(function () {});
      })
      .then(function () {
        return self.clients.matchAll({ type: 'window' });
      })
      .then(function (clients) {
        clients.forEach(function (client) {
          client.navigate(client.url);
        });
      }),
  );
});

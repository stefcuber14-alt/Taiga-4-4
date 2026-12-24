const CACHE="taiga-pwa-v2";
const CORE=["./","./index.html","./manifest.webmanifest","./icons/taiga-192.svg","./icons/taiga-512.svg"];
self.addEventListener("install",event=>{event.waitUntil((async()=>{
 const c=await caches.open(CACHE);
 await c.addAll(CORE);
 try{const r=await fetch("https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js",{mode:"no-cors"});await c.put("https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js",r);}catch(e){}
 await self.skipWaiting();
})());});
self.addEventListener("activate",event=>event.waitUntil((async()=>{for(const k of await caches.keys())if(k!==CACHE)await caches.delete(k);await self.clients.claim();})()));
self.addEventListener("fetch",event=>{const u=new URL(event.request.url);if(event.request.method!=="GET")return;
 if(u.origin===location.origin){event.respondWith((async()=>{const hit=await caches.match(event.request);if(hit)return hit;try{const r=await fetch(event.request);if(r.ok){const c=await caches.open(CACHE);c.put(event.request,r.clone());}return r;}catch(e){return caches.match("./index.html");}})());}
 else if(u.hostname==="cdnjs.cloudflare.com"){event.respondWith((async()=>{const hit=await caches.match(event.request);if(hit)return hit;return fetch(event.request);})());}
});
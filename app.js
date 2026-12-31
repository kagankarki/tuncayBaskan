(() => {
const A = window.AYARLAR;
const $ = id => document.getElementById(id);
const bekle = ms => new Promise(r => setTimeout(r, ms));
const rast = (a, b) => a + Math.random() * (b - a);
const sakin = matchMedia("(prefers-reduced-motion: reduce)").matches;
const el = (etiket, sinif, metin) => { const e = document.createElement(etiket); if (sinif) e.className = sinif; if (metin != null) e.textContent = metin; return e; };
const merkez = e => { const r = e.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; };

/* ---------- Ses efektleri (WebAudio) ---------- */
const ses = (() => {
  let ctx, ana, acik = true;
  const hazir = () => {
    if (!ctx) {
      const C = window.AudioContext || window.webkitAudioContext;
      if (!C) return false;
      ctx = new C(); ana = ctx.createGain(); ana.gain.value = acik ? .5 : 0; ana.connect(ctx.destination);
    }
    if (ctx.state === "suspended") ctx.resume();
    return true;
  };
  const ton = (f, sure, { tip = "sine", v = .3, son = f, gecik = 0 } = {}) => {
    if (!hazir()) return;
    const t = ctx.currentTime + gecik, o = ctx.createOscillator(), g = ctx.createGain();
    o.type = tip; o.frequency.setValueAtTime(f, t); o.frequency.exponentialRampToValueAtTime(son, t + sure);
    g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(v, t + .008); g.gain.exponentialRampToValueAtTime(.0008, t + sure);
    o.connect(g).connect(ana); o.start(t); o.stop(t + sure + .05);
  };
  const hisirti = (sure, frek, v = .3) => {
    if (!hazir()) return;
    const b = ctx.createBuffer(1, ctx.sampleRate * sure, ctx.sampleRate), d = b.getChannelData(0);
    for (let i = 0; i < d.length; i++) d[i] = (Math.random() * 2 - 1) * (1 - i / d.length) ** 2;
    const s = ctx.createBufferSource(), f = ctx.createBiquadFilter(), g = ctx.createGain();
    s.buffer = b; f.type = "bandpass"; f.frequency.value = frek; f.Q.value = .8; g.gain.value = v;
    s.connect(f).connect(g).connect(ana); s.start();
  };
  return {
    kagit: () => hisirti(.35, 2600, .5),
    kir: () => { hisirti(.12, 1400, 1.2); ton(180, .15, { tip: "triangle", son: 60, v: .5 }); },
    patla: () => hisirti(.3, 900, 1.2),
    firlat: () => { hisirti(.22, 1800, .5); ton(rast(420, 560), .2, { son: 900, v: .15 }); },
    kac: () => ton(rast(500, 700), .16, { tip: "triangle", son: 1300, v: .22 }),
    damga: () => { ton(120, .35, { son: 38, v: 1 }); hisirti(.14, 500, 1.6); },
    degistir() { acik = !acik; if (hazir()) ana.gain.setTargetAtTime(acik ? .5 : 0, ctx.currentTime, .03); return acik; },
  };
})();

/* ---------- Şarkı ----------
   Tarayıcılar ilk dokunuştan önce ses çalmaya çoğu zaman izin vermez. Önce hemen çalmayı
   dener, olmazsa ilk dokunuşta (yani zarfa basınca) baştan başlatır. */
const sarki = new Audio(A.sarki);
sarki.loop = true; sarki.preload = "auto"; sarki.volume = .8;
let sesAcik = true;
const cal = () => { if (sesAcik && !document.hidden && sarki.paused) sarki.play().catch(() => {}); };
cal();
addEventListener("click", e => { if (!e.target.closest("#sesBtn, #calBtn")) cal(); });
addEventListener("keydown", cal);
const sesAyar = acik => { // sağ alttaki ses düğmesi ile şarkı sayfasındaki düğme aynı şeyi yapar
  if (acik !== sesAcik) sesAcik = ses.degistir();
  $("sesBtn").setAttribute("aria-pressed", sesAcik);
  $("calBtn").textContent = sesAcik ? "Şarkıyı durdur" : "Şarkıyı çal";
  if (sesAcik) cal(); else sarki.pause();
};
$("sesBtn").onclick = $("calBtn").onclick = () => sesAyar(!sesAcik);
$("bastanBtn").onclick = () => { sarki.currentTime = 0; sesAyar(true); };
["play", "pause"].forEach(o => sarki.addEventListener(o, () => document.body.classList.toggle("caliyor", !sarki.paused)));
document.addEventListener("visibilitychange", () => { if (document.hidden) sarki.pause(); else cal(); });

/* ---------- Konfeti ve kalpler ---------- */
const parti = (() => {
  const c = $("konfeti"), x = c.getContext("2d");
  const renk = ["#a03a4e", "#2b5c9b", "#ffffff", "#f3c06b", "#e8909f", "#6f8a55"], kalpRenk = ["#a03a4e", "#e8909f", "#cf4a63", "#fff"];
  const kalp = new Path2D("M0 9C-17-3-10-14-4-12-1.500-11 0-8 0-7 0-8 1.500-11 4-12 10-14 17-3 0 9z");
  let P = [], calisiyor = false, onceki = 0, W, H, D;
  const boyut = () => { D = Math.min(devicePixelRatio || 1, innerWidth < 900 ? 1.5 : 2); W = innerWidth; H = innerHeight; c.width = W * D; c.height = H * D; };
  addEventListener("resize", boyut); boyut();
  const kare = z => {
    const dt = Math.min((z - onceki) / 16.7, 3); onceki = z;
    x.setTransform(D, 0, 0, D, 0, 0); x.clearRect(0, 0, W, H);
    P = P.filter(p => p.omur > 0 && p.y < H + 40);
    for (const p of P) {
      const s = p.surt ** dt;
      p.vx *= s; p.vy = p.vy * s + p.g * dt; p.x += (p.vx + Math.sin(p.f) * p.sal) * dt; p.y += p.vy * dt;
      p.f += .07 * dt; p.a += p.va * dt; p.omur -= dt;
      x.save(); x.translate(p.x, p.y); x.globalAlpha = Math.min(1, p.omur / 25); x.fillStyle = p.c;
      if (p.tip === "kalp") { x.rotate(Math.sin(p.f) * .35); x.scale(p.b / 14, p.b / 14); x.fill(kalp); }
      else if (p.tip === "ha") { x.rotate(p.a * .2); x.font = `900 ${p.b * 2}px Anybody, sans-serif`; x.textAlign = "center"; x.fillText("HA", 0, 0); }
      else { x.rotate(p.a); x.scale(1, Math.cos(p.f * 2.2)); x.fillRect(-p.b / 2, -p.b / 4, p.b, p.b / 2); }
      x.restore();
    }
    if (P.length) requestAnimationFrame(kare); else { calisiyor = false; x.clearRect(0, 0, W, H); }
  };
  const ekle = L => { P.push(...L); if (P.length > 700) P.splice(0, P.length - 700); if (!calisiyor && P.length) { calisiyor = true; onceki = performance.now(); requestAnimationFrame(kare); } };
  const tane = (px, py, vx, vy, tip) => ({ x: px, y: py, vx, vy, tip, g: tip === "kalp" ? .07 : .16, surt: .965, sal: rast(.2, 1.1), a: rast(0, 6), va: rast(-.15, .15), f: rast(0, 6), b: tip === "kalp" ? rast(12, 26) : tip === "ha" ? rast(11, 20) : rast(9, 16), omur: rast(130, 260), c: (tip === "kalp" ? kalpRenk : tip === "ha" ? ["#16265c", "#dc2f3c", "#fff"] : renk)[Math.floor(Math.random() * (tip === "kalp" ? 4 : tip === "ha" ? 3 : 6))] });
  return {
    patlat(px, py, n = 100, guc = 17, tipler = ["kagit", "kagit", "kalp"]) {
      if (sakin) n = Math.ceil(n / 5); else if (innerWidth < 700) n = Math.ceil(n * .6);
      ekle(Array.from({ length: n }, () => { const a = rast(0, Math.PI * 2), g = rast(.2, 1) * guc; return tane(px, py, Math.cos(a) * g, Math.sin(a) * g - guc * .45, tipler[Math.floor(Math.random() * tipler.length)]); }));
    },
    yagdir(n = 60) { if (sakin) n = 10; else if (innerWidth < 700) n = Math.ceil(n * .6); ekle(Array.from({ length: n }, () => tane(rast(0, W), rast(-H * .6, -20), 0, rast(1, 4), Math.random() < .45 ? "kalp" : "kagit"))); },
  };
})();

/* ---------- Yazıları yerleştir ---------- */
document.querySelectorAll("[data-isim]").forEach(e => { e.textContent = A.isim; });
document.title = A.isim;

const yaz = (metin, sinif) => {
  const p = el("p", sinif);
  metin.split(" ").forEach((k, i) => { if (i) p.append(" "); p.append(el("span", "", k)); });
  $("mektupIc").append(p);
};
yaz(A.mektup.hitap, "hitap"); A.mektup.paragraflar.forEach(p => yaz(p)); yaz(A.mektup.imza, "imza");

// Fotoğraf bütünüyle görünür, yanında animasyon ve altında espri durur
const videolar = [];
A.meslekler.forEach(m => {
  const k = el("article", "meslek"), im = el("img"), y = el("div", "meslek-yan"), v = el("video"), t = el("div", "meslek-yazi");
  k.style.setProperty("--zemin", m.zemin); k.style.setProperty("--yazi", m.yazi);
  im.loading = "lazy"; im.decoding = "async"; im.src = m.foto; im.alt = "";
  v.muted = v.loop = v.playsInline = true; v.setAttribute("muted", ""); v.setAttribute("playsinline", "");
  v.preload = "none"; v.poster = m.animasyon.replace(".mp4", ".webp"); v.src = m.animasyon;
  v.setAttribute("aria-hidden", "true"); videolar.push(v);
  t.append(el("h3", "", m.unvan), el("p", "", m.not)); y.append(v, t); k.append(im, y); $("meslekler").append(k);
});
// Sayfalar üst üste bindiği için alttakiler de "görünür" sayılır; telefon bu kadar videoyu
// birden kaldıramaz. Yalnızca en üstteki oynar, her gelişte baştan başlar, sıradaki hazırlanır.
if (!sakin && videolar.length) {
  const sayfalar = [...document.querySelectorAll(".meslek")];
  let aktif = -1, bekliyor = false;
  const hazirla = v => { if (v && v.preload !== "auto") { v.preload = "auto"; v.load(); } };
  const oynat = v => v.play().catch(() => {});
  const sec = () => {
    bekliyor = false;
    const h = innerHeight, kap = $("meslekler").getBoundingClientRect();
    if (kap.top < h * 2.5 && kap.bottom > 0) hazirla(videolar[0]);
    let yeni = -1;
    if (kap.bottom > h * .3) sayfalar.forEach((s, i) => { if (s.getBoundingClientRect().top < h * .4) yeni = i; });
    if (yeni === aktif) return;
    videolar[aktif]?.pause();
    aktif = yeni;
    const v = videolar[aktif];
    if (!v) return;
    hazirla(v); if (v.currentTime > .05) v.currentTime = 0;
    oynat(v); hazirla(videolar[aktif + 1]);
  };
  const iste = () => { if (!bekliyor) { bekliyor = true; requestAnimationFrame(sec); } };
  addEventListener("scroll", iste, { passive: true }); addEventListener("resize", iste); sec();
  // Düşük güç modunda telefon kendiliğinden oynatmaz: ilk dokunuşta yeniden dene
  const uyandir = () => { const v = videolar[aktif]; if (v?.paused) oynat(v); };
  addEventListener("touchend", uyandir, { passive: true });
  document.addEventListener("visibilitychange", () => { if (document.hidden) videolar[aktif]?.pause(); else uyandir(); });
}

$("urunAd").textContent = A.hediye.ad;
$("urunAciklama").textContent = A.hediye.aciklama;
$("gorselNotu").textContent = A.hediye.gorselNotu;
$("urunSoru").textContent = A.hediye.soru;
A.hediye.ozellikler.forEach(([a, b]) => { const d = el("div"); d.append(el("dt", "", a), el("dd", "", b)); $("ozellikler").append(d); });
A.final.buyuk.split(" ").forEach((k, i) => { if (i) $("buyuk").append(" "); const s = el("span", "", k); s.style.setProperty("--i", i); $("buyuk").append(s); });
$("finalAlt").textContent = A.final.alt;
$("finalImza").textContent = A.final.imza;
$("asagiBtn").textContent = A.final.asagi;

/* ---------- Şarkı sayfası: kapak ve çalarken parlayan sözler ---------- */
const S = A.sarkiSayfasi;
$("sarkiBaslik").textContent = S.baslik; $("sarkiAciklama").textContent = S.aciklama;
$("kapakAd").textContent = S.kapakAd; $("kapakKim").textContent = S.kapakKim; $("kapakFoto").src = S.kapakFoto;
const satirlar = [];
let kita = el("div");
S.sozler.forEach(s => {
  if (!s) { $("sozler").append(kita); kita = el("div"); return; }
  const p = el("p", "", s[1]); kita.append(p); satirlar.push({ t: s[0], p });
});
$("sozler").append(kita);
let calan = -1;
sarki.addEventListener("timeupdate", () => {
  let i = -1;
  satirlar.forEach((s, k) => { if (sarki.currentTime >= s.t) i = k; });
  if (i === calan) return;
  satirlar[calan]?.p.classList.remove("calan");
  calan = i;
  const p = satirlar[i]?.p, k = $("sozler");
  if (!p) return;
  p.classList.add("calan");
  // Yalnızca söz kutusunu kaydırır, sayfa yerinde kalır
  k.scrollTo({ top: p.offsetTop - k.clientHeight / 2 + p.offsetHeight / 2, behavior: sakin ? "auto" : "smooth" });
});

/* ---------- Mobil menü ---------- */
const menu = acik => { $("menu").classList.toggle("acik", acik); $("menuBtn").setAttribute("aria-expanded", acik); $("menuBtn").textContent = acik ? "Kapat" : "Menü"; };
$("menuBtn").onclick = () => menu(!$("menu").classList.contains("acik"));
$("menu").addEventListener("click", e => { if (e.target.closest("a")) menu(false); });
addEventListener("keydown", e => { if (e.key === "Escape") menu(false); });
document.addEventListener("click", e => { if (!e.target.closest(".ust")) menu(false); });

/* ---------- Açılış zarfı ---------- */
history.scrollRestoration = "manual";
let acildi = false;
$("zarf").onclick = async () => {
  if (acildi) return;
  acildi = true; window.scrollTo(0, 0);
  const z = $("zarf"), [x, y] = merkez(z);
  $("acilis").classList.add("aciliyor");
  ses.kir(); z.classList.add("acildi");
  await bekle(760);
  z.classList.add("cikti"); ses.patla();
  parti.patlat(x, y - 40, 170, 22);
  await bekle(300);
  parti.patlat(0, innerHeight * .85, 60, 25); parti.patlat(innerWidth, innerHeight * .85, 60, 25);
  await bekle(1500);
  $("acilis").classList.add("gitti"); document.body.classList.remove("kilitli"); $("site").inert = false;
};

/* ---------- Mektup kaydırdıkça aydınlanır ---------- */
const kelimeler = [...document.querySelectorAll("#mektupIc span")];
if (sakin) kelimeler.forEach(k => k.classList.add("okundu"));
else {
  let sirada = false;
  const oku = () => {
    sirada = false;
    const r = $("mektupIc").getBoundingClientRect();
    // Metnin üstü ekranın %80'ine gelince başlar, altı %65'ine gelince biter
    const oran = (innerHeight * .8 - r.top) / (r.height + innerHeight * .15);
    const n = Math.ceil(oran * kelimeler.length);
    kelimeler.forEach((k, i) => k.classList.toggle("okundu", i < n));
  };
  addEventListener("scroll", () => { if (!sirada) { sirada = true; requestAnimationFrame(oku); } }, { passive: true });
  addEventListener("resize", oku); oku();
}

/* ---------- Son anı (omuzdaki fotoğraf) görününce kutlama ---------- */
const sonMeslek = $("meslekler").lastElementChild;
if (sonMeslek) new IntersectionObserver(([g], o) => {
  if (!g.isIntersecting || !acildi) return;
  o.disconnect(); ses.patla(); parti.patlat(innerWidth / 2, innerHeight * .35, 110, 21);
}, { threshold: .75 }).observe(sonMeslek);

/* ---------- Kaçan "Düşüneyim" ---------- */
const dusun = $("dusunBtn"), kabul = $("kabulBtn"), yer = dusun.parentElement, bolum = $("hediye"), K = A.hediye.kacislar;
dusun.textContent = K[0];
let kacis = 0, sonKacis = 0, kabulEdildi = false;
const kesisir = (a, b, p) => a.x < b.right + p && a.x + a.w > b.left - p && a.y < b.bottom + p && a.y + a.h > b.top - p;
function kac(px, py) {
  if (kabulEdildi || kacis >= K.length || performance.now() - sonKacis < 260) return;
  sonKacis = performance.now(); kacis++;
  const B = bolum.getBoundingClientRect();
  if (kacis === 1) { // ilk kaçışta satırdan çıkıp bölümün içinde serbest dolaşır
    const r = dusun.getBoundingClientRect();
    yer.style.width = r.width + "px"; bolum.append(dusun); dusun.classList.add("kacak");
    dusun.style.transition = "none"; dusun.style.transform = `translate(${r.left - B.left}px, ${r.top - B.top}px)`;
    void dusun.offsetWidth; dusun.style.transition = "";
  }
  ses.kac();
  kabul.style.scale = 1 + Math.min(kacis, 7) * (innerWidth < 700 ? .006 : .03); // mobilde buton zaten tam genişlikte
  if (kacis === K.length) {
    const r = dusun.getBoundingClientRect();
    dusun.style.transition = "transform .9s cubic-bezier(.5,-.4,.8,.5)";
    dusun.style.transform = `translate(${r.left - B.left}px, ${B.height + 90}px) rotate(40deg)`;
    dusun.inert = true; return;
  }
  dusun.textContent = K[kacis];
  const w = dusun.offsetWidth, h = dusun.offsetHeight, Kb = kabul.getBoundingClientRect(), Sb = $("sesBtn").getBoundingClientRect();
  // Hem bölümün hem ekranın içinde kalan alan
  const x0 = 14, x1 = Math.max(x0, innerWidth - w - 28), y0 = Math.max(B.top, 0) + 14, y1 = Math.max(y0, Math.min(B.bottom, innerHeight) - h - 18);
  let iyi, puan = -1;
  for (let i = 0; i < 60; i++) {
    const a = { x: rast(x0, x1), y: rast(y0, y1), w, h };
    if (kesisir(a, Kb, 20) || kesisir(a, Sb, 8)) continue;
    const p = Math.min(Math.hypot(a.x + w / 2 - px, a.y + h / 2 - py), 420) + rast(0, 140);
    if (p > puan) { puan = p; iyi = a; }
  }
  if (iyi) dusun.style.transform = `translate(${iyi.x - B.left}px, ${iyi.y - B.top}px) rotate(${rast(-7, 7)}deg)`;
}
bolum.addEventListener("pointermove", e => {
  if (e.pointerType === "touch") return;
  const r = dusun.getBoundingClientRect();
  if (Math.hypot(Math.max(r.left - e.clientX, 0, e.clientX - r.right), Math.max(r.top - e.clientY, 0, e.clientY - r.bottom)) < 30) kac(e.clientX, e.clientY);
});
dusun.addEventListener("pointerdown", e => { e.preventDefault(); kac(e.clientX, e.clientY); });
dusun.addEventListener("click", () => kac(...merkez(dusun)));

/* ---------- Kabul edildi: Varlığın yeter ---------- */
kabul.onclick = async () => {
  if (kabulEdildi) return;
  kabulEdildi = true;
  dusun.style.opacity = 0; dusun.inert = true;
  ses.damga(); navigator.vibrate?.(60);
  parti.patlat(...merkez(kabul), 45, 14, ["kalp"]);
  await bekle(500);
  const f = $("final"); f.hidden = false; f.classList.add("goster");
  f.scrollIntoView({ behavior: sakin ? "auto" : "smooth" }); f.focus({ preventScroll: true });
  [900, 1700, 2700, 4000].forEach((ms, i) => setTimeout(() => {
    parti.patlat(innerWidth * [.5, .2, .8, .5][i], innerHeight * [.45, .35, .35, .3][i], 80, 19);
    if (i) parti.yagdir(60);
  }, ms));
};
$("basaBtn").onclick = () => {
  window.scrollTo({ top: 0, behavior: sakin ? "auto" : "smooth" });
  // Baştan okuyan için hediye bölümü yeniden hazır olsun
  setTimeout(() => {
    $("final").hidden = true; $("final").classList.remove("goster");
    kabulEdildi = false; kacis = 0; kabul.style.scale = "";
    yer.append(dusun); yer.style.width = ""; dusun.className = "btn cizgili"; dusun.style.cssText = ""; dusun.inert = false; dusun.textContent = K[0];
  }, 1600);
};
})();

// Bütün yazılar burada. Tırnakların içini değiştirip kaydetmen yeterli.
window.AYARLAR = {
  isim: "Baba, senin için",
  sarki: "assets/web/sarki.m4a",

  mektup: {
    hitap: "Canım babam,",
    paragraflar: [
      "Yukarıdaki fotoğrafta iki kolun var, ikisi de dolu. Yıllar geçti, bizim boyumuz uzadı, senin saçların beyazladı. O kollar hiç boşalmadı.",
      "Sen sevgini uzun uzun anlatmadın. “Vardın mı?” diye arayarak, “Paran var mı?” diye sorarak gösterdin. Ne demek istediğini büyüyünce anladık.",
      "İyi ki doğdun. İyi ki bizim babamızsın.",
    ],
    imza: "İdil ve Kağan",
  },

  // Anılar bölümü: babanın komik görevleri. Sırayı değiştirebilir, ekleyip çıkarabilirsin.
  // Animasyonlar blender/sahneler.py ile üretildi.
  meslekler: [
    { foto: "assets/web/smokin.webp",   animasyon: "assets/web/anim-ajan.mp4", zemin: "#d9dfe8", yazi: "#1a1613", unvan: "Gizli ajan",      not: "Kod adı 00Baba. Tek görevi, evde açık kalan ışıkları kapatmak." },
    { foto: "assets/web/toplanti.webp", animasyon: "assets/web/anim-mudur.mp4", zemin: "#7c3412", yazi: "#ffffff", unvan: "Genel müdür",     not: "Toplantı iki dakika sürdü. Karar: benim dediğim." },
    { foto: "assets/web/havuz.webp",    animasyon: "assets/web/anim-kaptan.mp4", zemin: "#0b67a3", yazi: "#ffffff", unvan: "Kaptan",          not: "Gemisi pembe. Tişörtünü çıkarmadı, çünkü mesai devam ediyor." },
    { foto: "assets/web/magara.webp",   animasyon: "assets/web/anim-kasif.mp4", zemin: "#2a1510", yazi: "#ffc48a", unvan: "Mağara kâşifi",   not: "Kilometrelerce yer altını inceledi. Kafasının arkasındaki eli fark etmedi." },
    { foto: "assets/web/ayna.webp",     animasyon: "assets/web/anim-model.mp4", zemin: "#98142d", yazi: "#ffffff", unvan: "Fotomodel",       not: "Kameraya bakması söylendi. Kendi bildiği yere baktı." },
    { foto: "assets/web/kral.webp",     animasyon: "assets/web/anim-kral.mp4", zemin: "#cfe3f1", yazi: "#1a1613", unvan: "Kral",            not: "Tahtı koltuk, hazinesi bilgisayarı ve siyah kablolu kulaklığı. Gizli gücü: duymuyormuş gibi yapıp duymak." },
    { foto: "assets/web/omuz.webp",     animasyon: "assets/web/anim-sofor.mp4", zemin: "#f3d9ab", yazi: "#1a1613", unvan: "Özel şoför",      not: "Taksimetreyi hiç açmadı. Dünyanın en güzel manzarası onun omzundaydı." },
  ],

  hediye: {
    ad: "Baba, bu yıl hediyen biziz",
    aciklama: "İdil ve Kağan olarak sana kendimizi hediye ediyoruz.",
    ozellikler: [
      ["Kaç tane?", "2 evlat. Biri tek başına verilmiyor."],
      ["Ne kadar geçerli?", "Ömür boyu"],
      ["Geri verilir mi?", "Hayır. Denendi, olmadı."],
      ["Fiyatı ne?", "Gelirken Taç Kraker ve Avşar Soda"],
    ],
    gorselNotu: "Fotoğraf biraz eski. O günden beri boyumuz uzadı.",
    soru: "Hediyeni kabul ediyor musun? Mavi düğmeye bas.",
    // "Düşüneyim" her kaçışta sıradaki yazıya geçer, sonuncudan sonra gider.
    kacislar: ["Düşüneyim", "Yakalayamadın", "Biraz yavaş kaldın", "Baba, ayıp oluyor", "Düşünecek ne var?", "Diğer buton güzel", "Yoruldum ama", "Tamam, gidiyorum"],
  },

  final: {
    buyuk: "Varlığın yeter.",
    alt: "Yani baba, başka hediyeye gerek yok. Sen yanımızda ol, bize yeter. İyi ki doğdun.",
    imza: "İdil ve Kağan",
    asagi: "Aşağıda sana bir şarkı var",
  },

  sarkiSayfasi: {
    baslik: "Bu şarkıyı sana biz yaptık",
    aciklama: "Şu an duyduğun şarkı bu. Sözleri de burada, çalan satır parlıyor.",
    kapakAd: "İyiikii Doğdunnn",
    kapakKim: "İdil ve Kağan",
    kapakFoto: "assets/web/kahkaha.webp",
    // [kaçıncı saniyede başlıyor, söz]. Boş satır kıta arasıdır.
    sozler: [
      [0, "Varlığınn yeterrr"], [50, "İyiikii Doğdun Babaaaa"], [56, "Kaç oldunn 25 miiii"],
      "",
      [62, "İdill senii seviyorumm dedii"], [73, "bu şarkının sözlerini yazarkenn"],
      "",
      [79, "Ben kağann tabiii daha anlam varii yükledimmm"], [88, "Bilmeyiz ki söz yazmayıııı"],
      "",
      [95, "Evde su bittiii bu aradaaa"], [101, "Annem gelirken su alsın dediiii"],
      "",
      [108, "İyikiii doğdunnn babaaaa"], [118, "Tuncay kral çok yaşaaaa"],
      "",
      [120, "Emeklerin büyük tabi"], [126, "Harbi kral hediye oldu dimiii"], [131, "Valla geldi aklımıza öyle"],
      [138, "şarkı yapmak keyifliydi, eğlendik"], [144, "belki sevinirsin dedikkk"],
      "",
      [149, "Ha yılbaşıda doğum gününe"], [182, "iyi denk geldii, Her yılın başııı"], [187, "Şarkı sözlerini bu kadar yazabildikk"],
      [193, "Seni seviyoruz"], [196, "Seviyoruz"], [200, "yoruz"], [202, "ruuuuzzzz"],
    ],
  },
};

"use strict";
(function () {
  const kok = document.documentElement;

  // Tema düğmesi
  document.querySelector(".tema")?.addEventListener("click", () => {
    const t = kok.dataset.tema === "koyu" ? "acik" : "koyu";
    kok.dataset.tema = t;
    try { localStorage.setItem("tema", t); } catch (e) { /* gizli mod */ }
  });

  // Telefon menüsü
  const menu = document.getElementById("menu");
  const ac = document.querySelector(".menu-ac");
  ac?.addEventListener("click", () => {
    const acik = menu.classList.toggle("acik");
    ac.setAttribute("aria-expanded", String(acik));
  });

  // E-posta adresi sayfada açık yazmaz; tıklanınca oluşturulur (spam toplayıcılar okuyamasın)
  document.querySelectorAll(".eposta-baglanti").forEach((a) => {
    a.addEventListener("click", (e) => {
      e.preventDefault();
      const adres = a.dataset.k + "@" + a.dataset.a;
      const konu = a.dataset.konu ? "?subject=" + encodeURIComponent(a.dataset.konu) : "";
      location.href = "mailto:" + adres + konu;
    });
  });

  // CV: yazdır / PDF
  document.querySelector(".yazdir")?.addEventListener("click", () => window.print());

  // Projeler: GitHub'daki diğer açık depolar (1 saat önbellekli)
  const liste = document.getElementById("repolar");
  if (liste) {
    const kullanici = liste.dataset.kullanici;
    const gizli = new Set((liste.dataset.gizle || "").split(",").map((s) => s.trim().toLowerCase()));
    const yaz = (repolar) => {
      const gorunur = repolar.filter((r) => !r.fork && !r.archived && !gizli.has(r.name.toLowerCase()))
        .sort((a, b) => new Date(b.pushed_at) - new Date(a.pushed_at));
      liste.replaceChildren(...gorunur.map((r) => {
        const a = document.createElement("a");
        a.className = "repo"; a.href = r.html_url; a.target = "_blank"; a.rel = "noopener";
        const sol = document.createElement("div");
        const ad = document.createElement("strong"); ad.textContent = r.name;
        const ac = document.createElement("span"); ac.textContent = r.description || "";
        sol.append(ad, ac);
        const sag = document.createElement("em"); sag.textContent = r.language || "";
        a.append(sol, sag);
        return a;
      }));
      if (!gorunur.length) liste.textContent = "";
    };
    let onbellek = null;
    try { onbellek = JSON.parse(localStorage.getItem("repolar") || "null"); } catch (e) { onbellek = null; }
    if (onbellek && Date.now() - onbellek.t < 3600e3) yaz(onbellek.r);
    else fetch("https:\/\/api.github.com/users/" + encodeURIComponent(kullanici) + "/repos?per_page=100&type=owner")
      .then((y) => y.ok ? y.json() : Promise.reject(y.status))
      .then((r) => { yaz(r); try { localStorage.setItem("repolar", JSON.stringify({ t: Date.now(), r })); } catch (e) { /* dolu */ } })
      .catch(() => { liste.innerHTML = ""; const a = document.createElement("a"); a.href = "https:\/\/github.com/" + kullanici; a.textContent = liste.dataset.gor || "GitHub →"; liste.append(a); });
  }
})();

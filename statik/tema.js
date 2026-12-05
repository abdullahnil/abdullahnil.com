/* Tema: sayfa çizilmeden önce uygulanır (yanıp sönme olmasın). Tercih yoksa sistemin teması. */
(function () {
  var t = null;
  try { t = localStorage.getItem("tema"); } catch (e) { /* gizli mod */ }
  if (!t) t = window.matchMedia("(prefers-color-scheme: dark)").matches ? "koyu" : "acik";
  document.documentElement.dataset.tema = t;
})();

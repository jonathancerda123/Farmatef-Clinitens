(() => {
const form = document.getElementById("user-filters");
if (!form) return;
const perfil = form.elements.namedItem("perfil"), area = form.elements.namedItem("area");
const sync = () => {
  area.disabled = perfil.value === "ADMIN";
  const ambos = Array.from(area.options).find(o => o.value === "AMBOS");
  if (ambos) { ambos.hidden = perfil.value === "RESTRICTED"; ambos.disabled = ambos.hidden; }
  if (area.disabled || (perfil.value === "RESTRICTED" && area.value === "AMBOS")) area.value = "";
};
perfil.addEventListener("change", sync); sync();
})();

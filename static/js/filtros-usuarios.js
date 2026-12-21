(() => {
const form = document.getElementById("user-filters");
if (!form) return;
const perfil = form.elements.namedItem("perfil"), area = form.elements.namedItem("area");
const sync = () => { area.disabled = perfil.value !== "" && perfil.value !== "MANAGER"; if (area.disabled) area.value = ""; };
perfil.addEventListener("change", sync); sync();
})();

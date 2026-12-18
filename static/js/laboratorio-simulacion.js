const filtroExamen = document.getElementById("lab-search");

if (filtroExamen) {
  const examenes = [...document.querySelectorAll("#lab-examenes [data-search]")]
    .map((tarjeta) => ({ tarjeta, control: tarjeta.querySelector("input[type=checkbox]") }));
  const lista = document.getElementById("lab-selected-list");
  const contador = document.getElementById("lab-count");
  const vacio = document.getElementById("lab-selection-empty");
  const sinResultados = document.getElementById("lab-no-results");
  const limite = document.getElementById("lab-max-notice");
  const continuar = document.getElementById("lab-next");
  const normalizar = (texto) => texto.normalize("NFD").replace(/\p{Diacritic}/gu, "").toLocaleLowerCase();

  function filtrar() {
    const busqueda = normalizar(filtroExamen.value.trim());
    for (const { tarjeta } of examenes) {
      tarjeta.hidden = !normalizar(tarjeta.dataset.search).includes(busqueda);
    }
    sinResultados.hidden = examenes.length === 0 || examenes.some(({ tarjeta }) => !tarjeta.hidden);
  }

  function sincronizarSeleccion() {
    const seleccionados = examenes.filter(({ control }) => control.checked);
    contador.textContent = `(${seleccionados.length})`;
    vacio.hidden = seleccionados.length > 0;
    continuar.disabled = seleccionados.length === 0 || seleccionados.length > 30;
    limite.hidden = seleccionados.length < 30;
    lista.replaceChildren();
    for (const { tarjeta, control } of examenes) {
      control.disabled = !control.checked && seleccionados.length >= 30;
      if (!control.checked) continue;
      const elemento = document.createElement("li");
      const nombre = document.createElement("span");
      nombre.textContent = tarjeta.dataset.name;
      const retirar = document.createElement("button");
      retirar.type = "button";
      retirar.className = "lab-remove";
      retirar.textContent = "×";
      retirar.setAttribute("aria-label", `Quitar ${tarjeta.dataset.name}`);
      retirar.addEventListener("click", () => {
        control.checked = false;
        sincronizarSeleccion();
        (tarjeta.hidden ? filtroExamen : control).focus();
      });
      elemento.append(nombre, retirar);
      lista.append(elemento);
    }
  }

  filtroExamen.addEventListener("input", filtrar);
  for (const { control } of examenes) control.addEventListener("change", sincronizarSeleccion);
  filtrar();
  sincronizarSeleccion();
}

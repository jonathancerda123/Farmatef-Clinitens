const filtroExamen = document.getElementById("lab-search");

if (filtroExamen) {
  const examenes = document.querySelectorAll("#lab-examenes [data-search]");
  const normalizar = (texto) => texto.normalize("NFD").replace(/\p{Diacritic}/gu, "").toLocaleLowerCase();

  filtroExamen.addEventListener("input", () => {
    const busqueda = normalizar(filtroExamen.value.trim());
    for (const examen of examenes) {
      examen.hidden = !normalizar(examen.dataset.search).includes(busqueda);
    }
  });
}

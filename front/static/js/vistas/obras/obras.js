import { limpiar_cache } from "../../servicios/cache.js";
import { $, nodo, fecha, api, estado } from "./comun.js";

let obras = [];

function pintar() {
    const texto = $("buscar-obra").value.toLowerCase();
    const filtro = $("estado-obra").value;
    const visibles = obras.filter((o) => o.nombre.toLowerCase().includes(texto) && (!filtro || estado(o) === filtro));
    $("cantidad-obras").textContent = `${visibles.length} obras`;
    $("lista-obras").replaceChildren(...visibles.map((o) => {
        const tarjeta = nodo("article", "", "tarjeta-obra");
        const cabecera = nodo("div", "", "encabezado-tarjeta-obra");
        cabecera.append(nodo("h2", o.nombre), nodo("span", estado(o), `estado-obra estado-${estado(o).toLowerCase()}`));
        const datos = nodo("div", "", "datos-obra");
        datos.append(nodo("div", `📍 ${o.ubicacion || "—"}`), nodo("div", `🛠 ${o.herramientas} herramientas`),
            nodo("div", `📅 Inicio: ${fecha(o.fecha_inicio)}`));
        const acciones = nodo("div", "", "acciones-obra");
        const enlace = nodo("a", "Ver detalle →");
        enlace.href = `/obras/${o.id}`;
        acciones.append(enlace);
        tarjeta.append(cabecera, datos, acciones);
        return tarjeta;
    }));
}

async function cargar() {
    obras = await api("/");
    pintar();
}

$("buscar-obra").addEventListener("input", pintar);
$("estado-obra").addEventListener("change", pintar);
$("limpiar-obras").addEventListener("click", () => { $("buscar-obra").value = $("estado-obra").value = ""; pintar(); });
$("nueva-obra").addEventListener("click", () => $("popup-nueva").showModal());
document.querySelector("[data-cerrar]").addEventListener("click", () => $("popup-nueva").close());
$("form-obra").addEventListener("submit", async (evento) => {
    evento.preventDefault();
    const datos = Object.fromEntries([...new FormData(evento.target)].map(([k, v]) => [k, v.trim() || null]));
    try {
        await api("/crear", "POST", datos);
        limpiar_cache();
        evento.target.reset();
        $("popup-nueva").close();
        await cargar();
    } catch (e) { alert(e.message); }
});

cargar().catch((e) => { $("cantidad-obras").textContent = e.message; });

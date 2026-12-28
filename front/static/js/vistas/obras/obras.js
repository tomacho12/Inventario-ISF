import { URL_API } from "../../configuracion.js";
import { limpiar_cache } from "../../servicios/cache.js";
import { obtener_usuario_logueado, ROL_ADMIN } from "../../servicios/usuario.js";

const $ = (id) => document.getElementById(id);
const nodo = (etiqueta, texto = "", clase = "") => {
    const e = document.createElement(etiqueta);
    e.textContent = texto;
    e.className = clase;
    return e;
};
const pesos = (n) => n == null ? "Sin precio" : Number(n).toLocaleString("es-AR", { style: "currency", currency: "ARS" });
const fecha = (f) => f ? new Date(f).toLocaleDateString("es-AR", { timeZone: "UTC" }) : "—";

async function api(ruta, metodo = "GET", cuerpo) {
    const r = await fetch(`${URL_API}/obras${ruta}`, {
        method: metodo, credentials: "include",
        headers: cuerpo && { "Content-Type": "application/json" },
        body: cuerpo && JSON.stringify(cuerpo),
    });
    if (!r.ok) throw new Error((await r.json().catch(() => ({}))).error || `Error HTTP ${r.status}`);
    return r.json();
}

let obras = [];
let es_admin = false;
const estado = (o) => o.fecha_fin && new Date(o.fecha_fin) < new Date() ? "Finalizada" : "Activa";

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
        const boton = nodo("button", "Ver detalle");
        boton.addEventListener("click", () => ver_detalle(o).catch((e) => alert(e.message)));
        acciones.append(boton);
        tarjeta.append(cabecera, datos, acciones);
        return tarjeta;
    }));
}

function tabla(titulos, filas) {
    if (!filas.length) return nodo("p", "No hay elementos en esta obra.");
    const t = nodo("table");
    for (const [i, fila] of [titulos, ...filas].entries()) {
        const tr = t.insertRow();
        for (const valor of fila) {
            const celda = nodo(i ? "td" : "th");
            celda.append(valor ?? "—");
            tr.append(celda);
        }
    }
    const caja = nodo("div", "", "tabla-obra");
    caja.append(t);
    return caja;
}

function boton_precio(consumible, obra) {
    const boton = nodo("button", pesos(consumible.precio));
    boton.title = "Cambiar precio";
    boton.addEventListener("click", async () => {
        const valor = prompt("Precio unitario", consumible.precio ?? "");
        if (!valor) return;
        try {
            await api(`/precio/${consumible.id}`, "PUT", { precio: Number(valor.replace(",", ".")) });
            await ver_detalle(obra);
        } catch (e) { alert(e.message); }
    });
    return boton;
}

async function ver_detalle(obra) {
    const { resumen: r, herramientas, consumibles } = await api(`/${obra.id}/detalle`);
    const popup = $("popup-detalle");
    const cerrar = nodo("button", "✕", "cerrar-popup-obra");
    cerrar.addEventListener("click", () => popup.close());

    const indicadores = [["Herramientas que pasaron", r.herramientas_total],
        ["Consumibles y zapatos: enviados / devueltos / neto", `${r.enviados} / ${r.devueltos} / ${r.enviados - r.devueltos}`]];
    if (es_admin) indicadores.push(["Costo de lo llevado", pesos(r.costo_llego)],
        ["Consumibles devueltos", pesos(r.costo_devuelto)], ["Roto (bajas)", pesos(r.costo_baja_rota)],
        ["Roto (reparable)", pesos(r.costo_reparable)], ["Perdido o robado", pesos(r.costo_perdida)]);
    const panel = nodo("div", "", "indicadores-obra");
    panel.append(...indicadores.map(([titulo, valor]) => {
        const caja = nodo("div");
        caja.append(nodo("small", titulo), nodo("strong", valor));
        return caja;
    }));

    const fila_consumible = (c) => [c.nombre, c.talle, `${c.cantidad} ${c.unidad_medida || ""}`,
        ...(es_admin ? [boton_precio(c, obra)] : [])];
    const columnas = ["Nombre", "Talle", "Cantidad", ...(es_admin ? ["Precio"] : [])];
    // "Zapatos" son los consumibles cuyo tipo es calzado
    const es_zapato = (c) => /zapat|bot[ií]n|bota|calzado/i.test(c.tipo);

    const secciones = [
        ["Herramientas", tabla(["Tipo", "Modelo", "Serie", "Estado", ...(es_admin ? ["Valor"] : [])],
            herramientas.map((h) => [h.tipo, h.modelo, h.serie, h.estado, ...(es_admin ? [pesos(h.valor)] : [])]))],
        ["Zapatos", tabla(columnas, consumibles.filter(es_zapato).map(fila_consumible))],
        ["Consumibles", tabla(columnas, consumibles.filter((c) => !es_zapato(c)).map(fila_consumible))],
    ].map(([titulo, contenido], i) => {
        const d = nodo("details");
        d.open = i === 0;
        d.append(nodo("summary", titulo), contenido);
        return d;
    });

    popup.replaceChildren(cerrar, nodo("h2", obra.nombre), panel, ...secciones);
    if (r.sin_precio) popup.insertBefore(nodo("p", `${r.sin_precio} movimientos de consumibles sin precio: el costo está incompleto.`), secciones[0]);
    if (!popup.open) popup.showModal();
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

obtener_usuario_logueado()
    .then((u) => { es_admin = u.rol_id === ROL_ADMIN; return cargar(); })
    .catch((e) => { $("cantidad-obras").textContent = e.message; });

import { $, nodo, pesos, fecha, api, estado } from "./comun.js";

const id = $("detalle-obra").dataset.id;
let datos;
let pestana = "Herramientas";

const es_admin = () => "costo_llego" in datos.resumen;
const es_zapato = (c) => /zapat|bot[ií]n|bota|calzado/i.test(c.tipo);
const clase_estado = (e = "") => /rot|perd|robad/i.test(e) ? "mal" : /repar|manten/i.test(e) ? "atencion" : "bien";
const listas = () => ({
    Herramientas: datos.herramientas,
    Zapatos: datos.consumibles.filter(es_zapato),
    Consumibles: datos.consumibles.filter((c) => !es_zapato(c)),
});

function caja(titulo, valor) {
    const e = nodo("div");
    e.append(nodo("small", titulo), nodo("strong", valor));
    return e;
}

// En el celular cada fila se ve como tarjeta: data-titulo rotula cada dato
function tabla(titulos, filas) {
    const t = nodo("table");
    const cabecera = t.createTHead().insertRow();
    cabecera.append(...titulos.map((x) => nodo("th", x)));
    const cuerpo = t.createTBody();
    for (const fila of filas) {
        const tr = cuerpo.insertRow();
        fila.forEach((valor, i) => {
            const td = tr.insertCell();
            td.dataset.titulo = titulos[i];
            td.append(valor ?? "—");
        });
    }
    return t;
}

function boton_precio(c) {
    const boton = nodo("button", pesos(c.precio), "precio");
    boton.title = "Cambiar precio";
    boton.addEventListener("click", async () => {
        const valor = prompt(`Precio unitario de ${c.nombre}`, c.precio ?? "");
        if (!valor) return;
        try {
            await api(`/precio/${c.id}`, "PUT", { precio: Number(valor.replace(",", ".")) });
            await cargar();
        } catch (e) { alert(e.message); }
    });
    return boton;
}

function pintar_lista() {
    const texto = $("buscar").value.toLowerCase();
    const filtro = $("filtro-estado").value;
    const son_herramientas = pestana === "Herramientas";
    $("filtro-estado").hidden = !son_herramientas;
    const items = listas()[pestana].filter((x) =>
        [x.tipo, x.nombre, x.modelo, x.serie, x.talle].join(" ").toLowerCase().includes(texto)
        && (!son_herramientas || !filtro || x.estado === filtro));

    if (!items.length) {
        $("lista").replaceChildren(nodo("p", "No hay elementos para mostrar.", "vacio"));
    } else if (son_herramientas) {
        const grupos = Map.groupBy ? Map.groupBy(items, (h) => h.tipo)
            : items.reduce((m, h) => m.set(h.tipo, [...(m.get(h.tipo) || []), h]), new Map());
        $("lista").replaceChildren(...[...grupos].map(([tipo, grupo]) => {
            const d = nodo("details");
            d.open = Boolean(texto || filtro) || grupos.size === 1;
            const resumen = nodo("summary", `${tipo} (${grupo.length})`);
            const problemas = grupo.filter((h) => clase_estado(h.estado) !== "bien").length;
            if (problemas) resumen.append(nodo("span", `${problemas} con problemas`, "estado mal"));
            d.append(resumen, tabla(["Modelo", "Serie", "Estado", ...(es_admin() ? ["Valor"] : [])],
                grupo.map((h) => [h.modelo, h.serie, nodo("span", h.estado || "—", `estado ${clase_estado(h.estado || "")}`),
                    ...(es_admin() ? [pesos(h.valor)] : [])])));
            return d;
        }));
    } else {
        $("lista").replaceChildren(tabla(["Nombre", "Talle", "Cantidad", ...(es_admin() ? ["Precio"] : [])],
            items.map((c) => [c.nombre, c.talle, `${c.cantidad} ${c.unidad_medida || ""}`,
                ...(es_admin() ? [boton_precio(c)] : [])])));
    }
}

function pintar_pestanas() {
    $("pestanas").replaceChildren(...Object.entries(listas()).map(([nombre, lista]) => {
        const b = nodo("button", `${nombre} ${lista.length}`, nombre === pestana ? "activa" : "");
        b.addEventListener("click", () => {
            pestana = nombre;
            $("buscar").value = "";
            pintar_pestanas();
            pintar_lista();
        });
        return b;
    }));
}

async function cargar() {
    const [obra, detalle] = await Promise.all([api(`/${id}`), api(`/${id}/detalle`)]);
    datos = detalle;
    const r = datos.resumen;
    $("titulo").replaceChildren(obra.nombre, nodo("span", estado(obra), `estado ${estado(obra) === "Activa" ? "bien" : "atencion"}`));
    $("datos").textContent = `📍 ${obra.ubicacion || "—"}  ·  📅 ${fecha(obra.fecha_inicio)} – ${fecha(obra.fecha_fin)}`;

    const indicadores = [caja("Herramientas hoy", datos.herramientas.length), caja("Pasaron en total", r.herramientas_total),
        caja("Consumibles y zapatos (neto)", r.enviados - r.devueltos)];
    if (es_admin()) {
        indicadores.push(caja("Roto + perdido", pesos(r.costo_baja_rota + r.costo_reparable + r.costo_perdida)));
        $("costos").replaceChildren(...[["Enviado", r.costo_llego], ["Devuelto (consumibles)", r.costo_devuelto],
            ["Roto (bajas)", r.costo_baja_rota], ["Roto (reparable)", r.costo_reparable],
            ["Perdido o robado", r.costo_perdida]].map(([t, v]) => caja(t, pesos(v))));
    }
    $("indicadores").replaceChildren(...indicadores);
    $("aviso").hidden = !r.sin_precio;
    $("aviso").textContent = `⚠ Hay ${r.sin_precio} movimientos sin precio: el costo está incompleto.`;

    const estados = [...new Set(datos.herramientas.map((h) => h.estado).filter(Boolean))];
    const elegido = $("filtro-estado").value;
    $("filtro-estado").replaceChildren(new Option("Todos los estados", ""), ...estados.map((e) => new Option(e)));
    $("filtro-estado").value = elegido;
    pintar_pestanas();
    pintar_lista();
}

$("buscar").addEventListener("input", pintar_lista);
$("filtro-estado").addEventListener("change", pintar_lista);
cargar().catch((e) => { $("titulo").textContent = e.message; });

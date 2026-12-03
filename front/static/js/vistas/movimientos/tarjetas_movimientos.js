import { formatear_fecha, separar_anio_mes_numero } from "../../utilidades.js";
import { obtener_detalle_movimiento } from "../../servicios/movimientos.js";
import { MESES } from "../../configuracion.js";


// Columnas del detalle ("Ver más"): [clave del dato, título]
// (el id de la base no se muestra)
const COLUMNAS_HERRAMIENTAS = [["herramienta", "herramienta"], ["marca", "marca"], ["modelo", "modelo"], ["serie", "serie"]];
const COLUMNAS_CONSUMIBLES = [["nombre", "consumible"], ["marca", "marca"], ["modelo", "modelo"], ["talle", "talle"], ["cantidad", "cantidad"]];

export async function crear_minitabla(datos, columnas_con_titulo = COLUMNAS_HERRAMIENTAS) {

    const tabla = document.createElement("table");
    tabla.classList.add("minitabla");

    const thead = tabla.createTHead();
    const fila_cabecera = document.createElement("tr");
    const columnas = columnas_con_titulo.map(([clave]) => clave);

    columnas_con_titulo.forEach(function([, titulo]) {
        const th = document.createElement("th");
        th.textContent = titulo;
        fila_cabecera.appendChild(th);
    });

    thead.appendChild(fila_cabecera);
    const tbody = tabla.createTBody();

    datos.forEach(function(dato) {

        const fila = document.createElement("tr");
        columnas.forEach(function(columna) {
            const td = document.createElement("td");
            td.textContent = dato[columna] ?? "";
            fila.appendChild(td);
        });

        tbody.appendChild(fila);
    });
    return tabla;
}

function crear_fecha(fecha) {

    const div_fecha = document.createElement("div");
    div_fecha.className = "fecha-movimiento";

    const fecha_formateada = formatear_fecha(fecha);
    const [dia, mes, anio] = separar_anio_mes_numero(fecha_formateada);

    const dia_strong = document.createElement("strong");
    dia_strong.textContent = dia;

    const mes_span = document.createElement("span");
    mes_span.textContent = MESES[mes - 1];

    const anio_small = document.createElement("small");
    anio_small.textContent = anio;

    div_fecha.append(
        dia_strong,
        mes_span,
        anio_small
    );

    return div_fecha;
}

/**
 * "Se trasladaron 3 herramientas y 2 consumibles", omitiendo lo que sea 0.
 */
function describir_contenido(movimiento) {
    const partes = [];
    const herramientas = movimiento["cantidad_herramientas"] ?? 0;
    const consumibles = movimiento["cantidad_consumibles"] ?? 0;

    if (herramientas) partes.push(`${herramientas} ${herramientas === 1 ? "herramienta" : "herramientas"}`);
    if (consumibles) partes.push(`${consumibles} ${consumibles === 1 ? "consumible" : "consumibles"}`);

    if (!partes.length) return "Sin elementos";

    const verbo = { "Ingreso": "Ingresaron", "Baja": "Se dieron de baja" }[movimiento["motivo"]] ?? "Se trasladaron";
    return `${verbo} ${partes.join(" y ")}`;
}

function crear_encabezado(movimiento) {

    const div_encabezado = document.createElement("div");
    div_encabezado.className = "encabezado-movimiento";

    const div_info = document.createElement("div");

    const h2_movimiento = document.createElement("h2");
    h2_movimiento.textContent =
        `Movimiento # ${movimiento["id"]}`;

    const span_cantidad = document.createElement("span");
    span_cantidad.className = "identificador-herramienta";
    span_cantidad.textContent = describir_contenido(movimiento);

    div_info.append(
        h2_movimiento,
        span_cantidad
    );

    const span_motivo = document.createElement("span");
    span_motivo.className = "etiqueta-movimiento";
    span_motivo.textContent = movimiento["motivo"];

    div_encabezado.append(
        div_info,
        span_motivo
    );

    return div_encabezado;
}

function crear_ubicacion(ubicacion, clase_punto, etiqueta) {

    const div_ubicacion = document.createElement("div");
    div_ubicacion.className = "ubicacion-movimiento";

    const span_punto = document.createElement("span");
    span_punto.className = `punto-ubicacion ${clase_punto}`;

    const div_info = document.createElement("div");

    const small = document.createElement("small");
    small.textContent = etiqueta;

    const strong = document.createElement("strong");
    strong.textContent = ubicacion;

    div_info.append(
        small,
        strong
    );

    div_ubicacion.append(
        span_punto,
        div_info
    );

    return div_ubicacion;
}

function crear_recorrido(movimiento) {

    const div_recorrido = document.createElement("div");
    div_recorrido.className = "recorrido-movimiento";

    // Un ingreso no tiene origen y una baja no tiene destino
    const origen = crear_ubicacion(
        movimiento["ubicacion_origen"] ?? "Ingreso al inventario",
        "punto-origen",
        "ORIGEN"
    );

    const destino = crear_ubicacion(
        movimiento["ubicacion_destino"] ?? (movimiento["estado_baja"] ? `Baja (${movimiento["estado_baja"]})` : "Baja"),
        "punto-destino",
        "DESTINO"
    );

    const span_flecha = document.createElement("span");
    span_flecha.className = "flecha-movimiento";
    span_flecha.textContent = "→";

    div_recorrido.append(
        origen,
        span_flecha,
        destino
    );

    return div_recorrido;
}

function crear_contenedor_herramientas() {

    const div_herramientas = document.createElement("div");
    div_herramientas.className = "herramientas-movimiento";
    div_herramientas.style.display = "none";

    return div_herramientas;
}

async function cargar_herramientas(div_herramientas, movimiento) {

    const detalle = await obtener_detalle_movimiento(
        movimiento["id"]
    );

    if (detalle.herramientas?.length) {
        div_herramientas.appendChild(await crear_minitabla(detalle.herramientas, COLUMNAS_HERRAMIENTAS));
    }
    if (detalle.consumibles?.length) {
        div_herramientas.appendChild(await crear_minitabla(detalle.consumibles, COLUMNAS_CONSUMIBLES));
    }
}

function alternar_herramientas(div_herramientas, enlace) {

    if (div_herramientas.style.display === "none") {

        div_herramientas.style.display = "block";
        enlace.textContent = "Ocultar";

    } else {

        div_herramientas.style.display = "none";
        enlace.textContent = "Ver más";
    }
}

function crear_detalles(movimiento) {

    const div_detalle = document.createElement("div");
    div_detalle.className = "detalles-movimiento";

    const span_nombre = document.createElement("span");
    span_nombre.textContent =
        `Usuario creador ${movimiento["nombre"]}`;

    const enlace = document.createElement("a");
    enlace.href = "#";
    enlace.textContent = "Ver más";

    const div_herramientas = crear_contenedor_herramientas();

    let cargada = false;

    enlace.addEventListener("click", async function(evento) {

        evento.preventDefault();

        if (!cargada) {

            await cargar_herramientas(
                div_herramientas,
                movimiento
            );

            cargada = true;
        }

        alternar_herramientas(
            div_herramientas,
            enlace
        );
    });

    div_detalle.append(
        span_nombre,
        enlace,
        div_herramientas
    );

    return div_detalle;
}

function crear_comentario(comentario) {

    const p = document.createElement("p");
    p.className = "comentario-movimiento";
    p.textContent = comentario;

    return p;
}

export function crear_tarjeta(movimiento) {

    const lista_movimientos =
        document.getElementById("lista-movimientos");

    const tarjeta = document.createElement("article");
    tarjeta.className = "tarjeta-movimiento";

    const div_fecha = crear_fecha(
        movimiento["fecha"]
    );

    const div_contenido = document.createElement("div");
    div_contenido.className = "contenido-movimiento";

    div_contenido.append(
        crear_encabezado(movimiento),
        crear_recorrido(movimiento),
        crear_detalles(movimiento),
        crear_comentario(movimiento["comentario"])
    );

    tarjeta.append(
        div_fecha,
        div_contenido
    );

    lista_movimientos.append(tarjeta);
}
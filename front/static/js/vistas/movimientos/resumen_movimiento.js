function crear_dato_resumen(texto, valor) {

    const div = document.createElement("div");
    div.className = "dato-resumen";

    const span = document.createElement("span");
    span.innerText = texto;

    const strong = document.createElement("strong");
    strong.innerText = valor;

    div.append(span, strong);

    return div;
}


function crear_enlace_historial() {

    const separador = document.createElement("div");
    separador.className = "separador-resumen";

    const enlace = document.createElement("a");
    enlace.className = "boton-ver-historial";
    enlace.href = "#";
    enlace.innerText = "Ver historial completo";

    return {
        separador,
        enlace
    };
}


/**
 * Arma el resumen del mes (panel derecho) y el contador del listado.
 *
 * @param {Object} datos_resumen - Totales del mes (total_mes, total_herramientas, total_obras).
 * @param {number} total_operaciones - Operaciones del listado con los filtros actuales.
 */
export async function crear_resumen(datos_resumen, total_operaciones) {

    const div_total_mov = document.getElementById("informacion-movimientos");
    div_total_mov.innerText = ""
    const strong = document.createElement("strong")
    strong.innerText = `Mostrando ${total_operaciones} movimientos`

    div_total_mov.append(strong)

    const aside = document.getElementById("resumen-movimientos");
    aside.innerText=""

    // Encabezado
    const encabezado = document.createElement("div");
    encabezado.className = "encabezado-resumen";

    const h2 = document.createElement("h2");
    h2.innerText = "Resumen";

    const span = document.createElement("span");
    span.innerText = "Este mes";

    encabezado.append(h2, span);


    // Datos
    const total_movimientos = crear_dato_resumen(
        "Movimientos realizados",
        datos_resumen["total_mes"]
    );

    const total_herramientas = crear_dato_resumen(
        "Herramientas trasladadas",
        datos_resumen["total_herramientas"]
    );

    const total_obras = crear_dato_resumen(
        "Obras involucradas",
        datos_resumen["total_obras"]
    );


    // Historial
    const historial = crear_enlace_historial();


    // Agregar elementos
    aside.append(
        encabezado,
        total_movimientos,
        total_herramientas,
        total_obras,
        historial.separador,
        historial.enlace
    );
}
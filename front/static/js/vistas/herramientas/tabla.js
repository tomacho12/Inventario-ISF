import { obtener_herramientas } from "../../servicios/herramientas.js";
import { CLAVES_HERRAMIENTAS, COLUMNAS_HERRAMIENTAS } from "../../configuracion.js";
import { crear_cabecera, agregar_datos, paginacion } from "../../utilidades.js";
import { mostrar_rapido } from "../../servicios/cache.js";
import { CLAVES } from "../../servicios/claves_cache.js";

/**
 * Solicita las herramientas al back según los filtros actuales
 * y repinta la tabla, el contador y la paginación.
 *
 * @param {Object} filtros - objeto de filtros (incluye "pagina").
 */
export async function cargar_tabla_herramientas(filtros) {
    // Muestra al instante lo último conocido para estos filtros y después lo actual
    await mostrar_rapido(
        "tabla-herramientas",
        CLAVES.herramientas(filtros),
        () => obtener_herramientas(filtros),
        herramientas => pintar_tabla(herramientas, filtros)
    );
}

function pintar_tabla(herramientas, filtros) {
    const tabla = document.getElementById("tabla-herramientas");

    const cantidad = document.getElementById("cantidad-herramientas");
    cantidad.innerHTML = herramientas.total_registros;

    tabla.innerHTML = "";

    crear_cabecera(tabla, COLUMNAS_HERRAMIENTAS);
    agregar_datos(tabla, herramientas.datos, CLAVES_HERRAMIENTAS);
    paginacion(
        herramientas.total_registros,
        herramientas.registros_por_pagina,
        () => cargar_tabla_herramientas(filtros),
        filtros
    );
}
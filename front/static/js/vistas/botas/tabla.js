import { COLUMNAS_BOTAS, CLAVES_BOTAS } from "../../configuracion.js";
import { obtener_consumibles } from "../../servicios/consumibles.js";
import { crear_cabecera, agregar_datos, paginacion } from "../../utilidades.js";
import { mostrar_rapido } from "../../servicios/cache.js";
import { CLAVES } from "../../servicios/claves_cache.js";

/**
 * Pide al back la página de botas según los filtros actuales
 * y repinta la tabla, el contador y la paginación.
 *
 * @param {Object} filtros - Filtros de la vista (incluye "tipo" y "pagina").
 */
export async function cargar_tabla_botas(filtros) {
    // Muestra al instante lo último conocido para estos filtros y después lo actual
    await mostrar_rapido(
        "tabla-botas",
        CLAVES.botas(filtros),
        () => obtener_consumibles(filtros),
        respuesta => pintar_tabla(respuesta, filtros)
    );
}

function pintar_tabla(respuesta, filtros) {

    const tabla = document.getElementById("tabla-botas");
    const cantidad = document.getElementById("cantidad-registros");
    const total = respuesta.total_registros;

    tabla.innerHTML = "";
    crear_cabecera(tabla, COLUMNAS_BOTAS);
    agregar_datos(tabla, respuesta.datos, CLAVES_BOTAS);

    cantidad.textContent = total === 1 ? "1 registro" : `${total} registros`;

    paginacion(
        total,
        respuesta.registros_por_pagina,
        () => cargar_tabla_botas(filtros),
        filtros
    );
}

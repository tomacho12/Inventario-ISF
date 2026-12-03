import { COLUMNAS_CONSUMIBLES, CLAVES_CONSUMIBLES } from "../../configuracion.js";
import { obtener_consumibles } from "../../servicios/consumibles.js";
import { crear_cabecera, agregar_datos, paginacion } from "../../utilidades.js";
import { mostrar_rapido } from "../../servicios/cache.js";
import { CLAVES } from "../../servicios/claves_cache.js";

/**
 * Pide al back la página de consumibles según los filtros actuales
 * y repinta la tabla, el contador y la paginación.
 *
 * @param {Object} filtros - Filtros de la vista (incluye "pagina").
 */
export async function cargar_tabla_consumibles(filtros) {
    // Muestra al instante lo último conocido para estos filtros y después lo actual
    await mostrar_rapido(
        "tabla-consumibles",
        CLAVES.consumibles(filtros),
        () => obtener_consumibles(filtros),
        respuesta => pintar_tabla(respuesta, filtros)
    );
}

function pintar_tabla(respuesta, filtros) {

    const tabla = document.getElementById("tabla-consumibles");
    const cantidad = document.getElementById("cantidad-registros");
    const total = respuesta.total_registros;

    // La cantidad se muestra con su unidad: "500 metros", "8 par"
    const filas = respuesta.datos.map(consumible => ({
        ...consumible,
        cantidad_con_unidad: [consumible.cantidad, consumible.unidad_medida].filter(v => v !== null && v !== "").join(" "),
    }));

    tabla.innerHTML = "";
    crear_cabecera(tabla, COLUMNAS_CONSUMIBLES);
    agregar_datos(tabla, filas, CLAVES_CONSUMIBLES);

    cantidad.textContent = total === 1 ? "1 registro" : `${total} registros`;

    paginacion(
        total,
        respuesta.registros_por_pagina,
        () => cargar_tabla_consumibles(filtros),
        filtros
    );
}

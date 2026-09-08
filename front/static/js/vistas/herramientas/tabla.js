import { obtener_herramientas } from "../../servicios/herramientas.js";
import { CLAVES_HERRAMIENTAS, COLUMNAS_HERRAMIENTAS, REGISTRO_POR_PAGINA } from "../../configuracion.js";
import { crear_cabecera, agregar_datos, paginacion } from "../../utilidades.js";

/**
 * Solicita las herramientas al back según los filtros actuales
 * y repinta la tabla, el contador y la paginación.
 *
 * @param {Object} filtros - objeto de filtros (incluye "pagina").
 */
export async function cargar_tabla_herramientas(filtros) {
    const herramientas = await obtener_herramientas(filtros);
    const tabla = document.getElementById("tabla-herramientas");

    const cantidad = document.getElementById("cantidad-herramientas");
    cantidad.innerHTML = herramientas.total_registros;

    tabla.innerHTML = "";

    crear_cabecera(tabla, COLUMNAS_HERRAMIENTAS);
    agregar_datos(tabla, herramientas.datos, CLAVES_HERRAMIENTAS);
    paginacion(
        herramientas.total_registros,
        REGISTRO_POR_PAGINA,
        () => cargar_tabla_herramientas(filtros),
        filtros
    );
}
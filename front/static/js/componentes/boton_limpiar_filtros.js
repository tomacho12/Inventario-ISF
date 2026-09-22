import { limpiar_filtros } from "../utilidades.js";

/**
 * Configura el botón que limpia los filtros de una vista.
 *
 * @param {string} idBoton - id del botón en el DOM.
 * @param {Object} filtros - objeto de filtros a limpiar.
 * @param {Array} clavesFiltros - claves del objeto filtros que deben eliminarse.
 * @param {Function} onLimpiar - callback a ejecutar tras limpiar.
 */
export function configurar_boton_limpiar_filtros(
    idBoton,
    filtros,
    clavesFiltros,
    onLimpiar
) {
    const boton = document.getElementById(idBoton);

    if (!boton) {
        return;
    }

    boton.addEventListener("click", function () {
        limpiar_filtros(
            filtros,
            clavesFiltros,
            onLimpiar
        );
    });
}
import { limpiar_filtros } from "../utilidades.js";

/**
 * Configura el botón que limpia los filtros de una vista.
 * No hace nada si el botón no existe en el DOM (vistas que no lo usan).
 *
 * @param {string} idBoton - id del botón en el DOM.
 * @param {Object} filtros - objeto de filtros a limpiar.
 * @param {Function} onLimpiar - callback a ejecutar tras limpiar (ej. recargar tabla).
 */
export function configurar_boton_limpiar_filtros(idBoton, filtros, onLimpiar) {
    const boton = document.getElementById(idBoton);

    if (!boton) {
        return;
    }

    boton.addEventListener("click", function () {
        limpiar_filtros(filtros, onLimpiar);
    });
}
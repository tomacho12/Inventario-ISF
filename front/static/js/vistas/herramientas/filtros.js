import { configurar_filtro_select } from "../../componentes/filtro_select.js";
import { obtener_obras } from "../../servicios/obras.js";
import { obtener_estados } from "../../servicios/estados.js";
import { obtener_tipos_herramientas } from "../../servicios/tipos_herramientas.js";

/**
 * Configura los 3 selects de filtro de la vista de herramientas
 * (obra, estado, tipo de herramienta) usando el componente genérico.
 *
 * @param {Object} filtros - objeto compartido de filtros de la vista.
 * @param {Function} onCambio - callback a ejecutar cuando cambia cualquier filtro.
 */
export function configurar_filtros_herramientas(filtros, onCambio) {
    configurar_filtro_select({
        idSelect: "filtro-obra",
        obtenerOpciones: obtener_obras,
        claveFiltro: "obra",
        campoTexto: "nombre",
        filtros,
        onCambio,
    });

    configurar_filtro_select({
        idSelect: "filtro-estado",
        obtenerOpciones: obtener_estados,
        claveFiltro: "estado",
        campoTexto: "estado",
        filtros,
        onCambio,
    });

    configurar_filtro_select({
        idSelect: "filtro-tipo",
        obtenerOpciones: obtener_tipos_herramientas,
        claveFiltro: "tipoherramienta",
        campoTexto: "tipos",
        filtros,
        onCambio,
    });
}
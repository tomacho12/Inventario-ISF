import { configurar_filtro_select } from "../../componentes/filtro_select.js";
import { obtener_obras } from "../../servicios/obras.js";
import { obtener_colaboradores } from "../../servicios/usuario.js";

/**
 * Configura los 3 selects de filtro de la vista de herramientas
 * (obra, estado, tipo de herramienta) usando el componente genérico.
 *
 * @param {Object} filtros - objeto compartido de filtros de la vista.
 * @param {Function} onCambio - callback a ejecutar cuando cambia cualquier filtro.
 */
export function configurar_filtros_movimientos(filtros, onCambio) {
    configurar_filtro_select({
        idSelect: "filtro-origen",
        obtenerOpciones: obtener_obras,
        claveFiltro: "ubicacion_origen",
        campoTexto: "nombre",
        filtros,
        onCambio,
    });

    configurar_filtro_select({
        idSelect: "filtro-destino",
        obtenerOpciones: obtener_obras,
        claveFiltro: "ubicacion_destino",
        campoTexto: "nombre",
        filtros,
        onCambio,
    });

    configurar_filtro_select({
        idSelect: "filtro-usuario",
        obtenerOpciones: obtener_colaboradores,
        claveFiltro: "colaborador",
        campoTexto: "nombre",
        filtros,
        onCambio,
    });

}
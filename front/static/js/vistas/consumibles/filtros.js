import { configurar_filtro_select } from "../../componentes/filtro_select.js";
import { obtener_obras } from "../../servicios/obras.js";
import { obtener_tipos_consumibles } from "../../servicios/tipos_consumibles.js";

/**
 * Configura los filtros de la página Consumibles (búsqueda, obra y tipo).
 * Se aplican en el back: cada cambio vuelve a la página 1 y recarga la tabla.
 *
 * @param {Object} filtros - Objeto compartido de filtros de la vista.
 * @param {Function} al_filtrar - Recarga la tabla con los filtros actuales.
 */
export function configurar_filtros_consumibles(filtros, al_filtrar) {
    const aplicar = () => {
        filtros.pagina = 1;
        al_filtrar();
    };

    configurar_filtro_select({
        idSelect: "obra",
        obtenerOpciones: obtener_obras,
        claveFiltro: "obra",
        campoTexto: "nombre",
        filtros,
        onCambio: aplicar,
    });

    configurar_filtro_select({
        idSelect: "filtro-tipo",
        obtenerOpciones: obtener_tipos_consumibles,
        claveFiltro: "tipo",
        campoTexto: "tipo",
        filtros,
        onCambio: aplicar,
    });

    const buscar = document.getElementById("buscar");
    const aplicar_busqueda = () => {
        filtros.buscar = buscar.value.trim();
        aplicar();
    };

    document.getElementById("boton-filtrar").addEventListener("click", aplicar_busqueda);
    buscar.addEventListener("keydown", (evento) => {
        if (evento.key === "Enter") {
            aplicar_busqueda();
        }
    });
}

import { configurar_filtro_select } from "../../componentes/filtro_select.js";
import { obtener_obras } from "../../servicios/obras.js";

// Talles de calzado que se ofrecen en el filtro
const TALLE_MINIMO = 35;
const TALLE_MAXIMO = 46;

/**
 * Configura los filtros de la página Botas (búsqueda, obra y talle).
 * Los filtros se aplican en el back: cada cambio vuelve a la página 1
 * y recarga la tabla.
 *
 * @param {Object} filtros - Objeto compartido de filtros de la vista.
 * @param {Function} al_filtrar - Recarga la tabla con los filtros actuales.
 */
export function configurar_filtros_botas(filtros, al_filtrar) {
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

    const select_talle = document.getElementById("filtro-talle");
    for (let talle = TALLE_MINIMO; talle <= TALLE_MAXIMO; talle++) {
        const opcion = document.createElement("option");
        opcion.value = talle;
        opcion.textContent = talle;
        select_talle.append(opcion);
    }
    select_talle.addEventListener("change", () => {
        filtros.talle = select_talle.value;
        aplicar();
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

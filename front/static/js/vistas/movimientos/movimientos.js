import { obtener_movimientos, obtener_resumen_movimientos} from "../../servicios/movimientos.js";
import { crear_tarjeta } from "./tarjetas_movimientos.js";
import { crear_resumen } from "./resumen_movimiento.js";
import { configurar_filtros_movimientos } from "./filtros.js";
import { configurar_boton_limpiar_filtros } from "../../componentes/boton_limpiar_filtros.js";

const FILTROS = {pagina: 1};
const CLAVES_FILTROS = [ "origen", "destino", "usuario"];

function limpiar_filtros_movimientos() {
    document.getElementById("filtro-origen").value = "";
    document.getElementById("filtro-destino").value = "";
    document.getElementById("filtro-usuario").value = "";

    cargar_movimientos();
}

async function cargar_movimientos() {

    const operaciones = await obtener_movimientos(FILTROS);
    const lista_movimientos = document.getElementById("lista-movimientos");
    lista_movimientos.innerHTML = "";

    for (const dato of operaciones) {
        crear_tarjeta(dato);
    }
    const resumen_movimientos = await obtener_resumen_movimientos(FILTROS);
    crear_resumen(resumen_movimientos);
}


function cambiar_filtro() {
    FILTROS.pagina = 1;
    cargar_movimientos();
}


export async function main() {

    await cargar_movimientos();

    configurar_filtros_movimientos(
        FILTROS,
        cambiar_filtro
    );

    configurar_boton_limpiar_filtros(
        "boton-limpiar-movimientos",
        FILTROS,
        CLAVES_FILTROS,
        limpiar_filtros_movimientos
    );
}


main();
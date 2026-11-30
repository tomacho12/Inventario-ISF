import { obtener_operaciones, obtener_resumen_movimientos} from "../../servicios/movimientos.js";
import { crear_tarjeta } from "./tarjetas_movimientos.js";
import { crear_resumen } from "./resumen_movimiento.js";
import { configurar_filtros_movimientos } from "./filtros.js";
import { configurar_boton_limpiar_filtros } from "../../componentes/boton_limpiar_filtros.js";
import { configurar_popup_movimiento } from "./popup_movimiento.js";
import { paginacion } from "../../utilidades.js";

const FILTROS = {pagina: 1};
const CLAVES_FILTROS = [ "ubicacion_origen", "ubicacion_destino", "colaborador", "operacion"];

function limpiar_filtros_movimientos() {
    document.getElementById("filtro-origen").value = "";
    document.getElementById("filtro-destino").value = "";
    document.getElementById("filtro-usuario").value = "";

    cambiar_filtro();
}
/**
 * Toma lo ingresado por el usuario en el input y lo agrega al FILTROS como operacion:valor
 */
function configurar_busqueda_operacion() {
    const input = document.getElementById("busqueda-movimientos");

    input.addEventListener("input", () => {
        FILTROS.operacion = input.value;
        cambiar_filtro();
    });
}
/**
 * Crea y carga las tarjetas de los movimientos realizados
 */
async function cargar_movimientos() {

    const operaciones = await obtener_operaciones(FILTROS);
    const lista_movimientos = document.getElementById("lista-movimientos");
    lista_movimientos.innerHTML = "";

    for (const dato of operaciones.datos) {
        crear_tarjeta(dato);
    }

    paginacion(
        operaciones.total_registros,
        operaciones.registros_por_pagina,
        cargar_movimientos,
        FILTROS
    );
    const resumen_movimientos = await obtener_resumen_movimientos(FILTROS);
    crear_resumen(resumen_movimientos, operaciones.total_registros);
}
/**
 * Reestablece filtro a defaoult
 */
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

    configurar_busqueda_operacion();

    configurar_boton_limpiar_filtros(
        "boton-limpiar-movimientos",
        FILTROS,
        CLAVES_FILTROS,
        limpiar_filtros_movimientos
    );

    configurar_popup_movimiento();

    document.addEventListener("movimientos:actualizar", async () => {
    await cargar_movimientos();
    });
}


main();
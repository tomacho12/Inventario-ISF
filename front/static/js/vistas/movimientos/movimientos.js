import { obtener_movimientos, obtener_resumen_movimientos} from "../../servicios/movimientos.js";
import { crear_tarjeta } from "./tarjetas_movimientos.js";
import { crear_resumen } from "./resumen_movimiento.js";
import { configurar_filtros_movimientos } from "./filtros.js";
import { configurar_boton_limpiar_filtros } from "../../componentes/boton_limpiar_filtros.js";
import { configurar_popup_movimiento } from "./popup_movimiento.js";
import { paginacion } from "../../utilidades.js";
import { mostrar_rapido } from "../../servicios/cache.js";
import { CLAVES } from "../../servicios/claves_cache.js";

const FILTROS = {pagina: 1};
const CLAVES_FILTROS = [ "ubicacion_origen", "ubicacion_destino", "colaborador", "numero"];

function limpiar_filtros_movimientos() {
    document.getElementById("filtro-origen").value = "";
    document.getElementById("filtro-destino").value = "";
    document.getElementById("filtro-usuario").value = "";

    cambiar_filtro();
}
/**
 * Toma lo ingresado por el usuario en el input y lo agrega al FILTROS como numero:valor
 */
function configurar_busqueda_numero() {
    const input = document.getElementById("busqueda-movimientos");

    input.addEventListener("input", () => {
        FILTROS.numero = input.value;
        cambiar_filtro();
    });
}
/**
 * Crea y carga las tarjetas de los movimientos realizados
 */
async function cargar_movimientos() {
    // Muestra al instante lo último conocido para estos filtros y después lo actual.
    // El listado y el resumen salen juntos, en vez de esperar uno a otro.
    await mostrar_rapido(
        "lista-movimientos",
        CLAVES.movimientos(FILTROS),
        () => Promise.all([obtener_movimientos(FILTROS), obtener_resumen_movimientos()]),
        ([movimientos, resumen_movimientos]) => pintar_movimientos(movimientos, resumen_movimientos)
    );
}

function pintar_movimientos(movimientos, resumen_movimientos) {
    const lista_movimientos = document.getElementById("lista-movimientos");
    lista_movimientos.innerHTML = "";

    for (const dato of movimientos.datos) {
        crear_tarjeta(dato);
    }

    paginacion(
        movimientos.total_registros,
        movimientos.registros_por_pagina,
        cargar_movimientos,
        FILTROS
    );
    crear_resumen(resumen_movimientos, movimientos.total_registros);
}
/**
 * Reestablece filtro a defaoult
 */
function cambiar_filtro() {
    FILTROS.pagina = 1;
    cargar_movimientos();
}

export async function main() {

    // El popup se conecta primero, para que "Nuevo movimiento" ande apenas se ve la página
    configurar_popup_movimiento();

    await cargar_movimientos();

    configurar_filtros_movimientos(
        FILTROS,
        cambiar_filtro
    );

    configurar_busqueda_numero();

    configurar_boton_limpiar_filtros(
        "boton-limpiar-movimientos",
        FILTROS,
        CLAVES_FILTROS,
        limpiar_filtros_movimientos
    );

    document.addEventListener("movimientos:actualizar", async () => {
    await cargar_movimientos();
    });
}


main();
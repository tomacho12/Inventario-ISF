import { obtener_consumibles } from "../../servicios/consumibles.js";
import { obtener_id_tipo_calzado } from "../../servicios/tipos_consumibles.js";
import { pintar_tabla_botas } from "./tabla.js";
import { cargar_opciones_filtros, aplicar_filtros, configurar_filtros } from "./filtros.js";
import { configurar_popup_botas } from "./popup.js";

// Todas las botas del nodo; los filtros se aplican sobre esta lista.
let BOTAS = [];

function recargar_tabla() {
    pintar_tabla_botas(aplicar_filtros(BOTAS));
}

async function cargar_botas() {
    const id_tipo_calzado = await obtener_id_tipo_calzado();

    if (id_tipo_calzado === null) {
        console.error("No existe el tipo de consumible de calzado de seguridad.");
        return;
    }

    const respuesta = await obtener_consumibles({ tipo: id_tipo_calzado });
    BOTAS = respuesta.datos;

    cargar_opciones_filtros(BOTAS);
    recargar_tabla();
}

function main() {
    configurar_filtros(recargar_tabla);
    configurar_popup_botas();
    cargar_botas();
}

main();

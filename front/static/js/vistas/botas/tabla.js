import { COLUMNAS_BOTAS, CLAVES_BOTAS } from "../../configuracion.js";
import { crear_cabecera, agregar_datos } from "../../utilidades.js";

/**
 * Repinta la tabla de botas y el contador de registros.
 *
 * @param {Array<Object>} botas - Botas a mostrar (ya filtradas).
 */
export function pintar_tabla_botas(botas) {
    const tabla = document.getElementById("tabla-botas");
    const cantidad = document.getElementById("cantidad-registros");

    tabla.innerHTML = "";
    crear_cabecera(tabla, COLUMNAS_BOTAS);
    agregar_datos(tabla, botas, CLAVES_BOTAS);

    cantidad.textContent = botas.length === 1
        ? "1 registro"
        : `${botas.length} registros`;
}

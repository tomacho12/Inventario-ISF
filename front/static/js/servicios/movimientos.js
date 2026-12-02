import { URL_API } from "../configuracion.js";

// Obtiene los movimientos del nodo, paginados y filtrados
export async function obtener_movimientos(filtros){
    const parametros = new URLSearchParams(filtros);
    const respuesta = await fetch(`${URL_API}/movimientos/?${parametros.toString()}`, {credentials:"include"});
    const movimientos =  await respuesta.json();
    return movimientos;
};

export async function obtener_resumen_movimientos(){
    const respuesta = await fetch(`${URL_API}/movimientos/resumen`,{credentials:"include"});
    const movimientos =  await respuesta.json();
    return movimientos;
};

/**
 * Lo que viajó en un movimiento: {herramientas: [...], consumibles: [...]}.
 */
export async function obtener_detalle_movimiento(id) {
    const respuesta = await fetch(`${URL_API}/movimientos/${id}`, {credentials:"include"});
    return await respuesta.json();
}

/**
 * Registra un movimiento.
 *
 * @param {Object} datos - Datos del traslado y elementos del movimiento.
 * @returns {Promise<Object>} Resultado del registro.
 */
export async function registrar_movimiento(datos) {
    const respuesta = await fetch(
        `${URL_API}/movimientos/`,
        {
            method: "POST",
            credentials: "include",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(datos)
        }
    );

    const resultado = await respuesta.json().catch(() => ({}));

    if (!respuesta.ok) {
        throw new Error(
            resultado.error || "No se pudo registrar el movimiento."
        );
    }

    return resultado;
}
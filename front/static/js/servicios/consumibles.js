
import { URL_API } from "../configuracion.js";

/**
 * Obtiene los consumibles disponibles para un movimiento
 * desde la obra de origen indicada.
 *
 * @param {number} id_obra - Identificador de la obra de origen.
 * @returns {Promise<Object>} Consumibles disponibles.
 */
export async function obtener_consumibles_para_movimiento(id_obra) {
    const parametros = new URLSearchParams({
        obra: id_obra
    });

    const respuesta = await fetch(
        `${URL_API}/consumibles/para-movimiento?${parametros.toString()}`,
        {
            credentials: "include"
        }
    );

    if (!respuesta.ok) {
        throw new Error(
            `Error al obtener consumibles: HTTP ${respuesta.status}`
        );
    }

    return await respuesta.json();
}

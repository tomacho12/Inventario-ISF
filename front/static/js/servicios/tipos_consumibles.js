import { URL_API } from "../configuracion.js";
import { una_vez } from "./cache.js";

export const TIPO_CALZADO = "Calzado de Seguridad";

// Tipos de consumibles (una sola vez por página)
export function obtener_tipos_consumibles() {
    return una_vez("tipos_consumibles", async () => {
        const respuesta = await fetch(`${URL_API}/tiposconsumibles/`, { credentials: "include" });

        if (!respuesta.ok) {
            throw new Error(
                `Error al obtener tipos de consumibles: HTTP ${respuesta.status}`
            );
        }

        return await respuesta.json();
    });
}

/**
 * Busca el id del tipo de consumible de las botas.
 *
 * @returns {Promise<number|null>} Id del tipo, o null si no existe.
 */
export async function obtener_id_tipo_calzado() {
    const tipos = await obtener_tipos_consumibles();
    const calzado = tipos.find(tipo => tipo.tipo === TIPO_CALZADO);
    return calzado ? calzado.id : null;
}

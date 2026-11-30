import { URL_API } from "../configuracion.js";

/**
 * Obtiene los consumibles del nodo del usuario.
 *
 * Ejemplos:
 *   obtener_consumibles()                                   → todos
 *   obtener_consumibles({ tipo: id_botas })                 → página Botas
 *   obtener_consumibles({ obra: 1, con_stock: true })       → popup de movimientos
 *
 * @param {Object} [filtros]
 * @param {number} [filtros.tipo] - Id del tipo de consumible.
 * @param {number} [filtros.obra] - Id de la obra donde están.
 * @param {boolean} [filtros.con_stock] - true para excluir los que tienen cantidad 0.
 * @returns {Promise<Object>} Respuesta con los consumibles en "datos".
 */
export async function obtener_consumibles(filtros = {}) {
    const parametros = new URLSearchParams();

    for (const [clave, valor] of Object.entries(filtros)) {
        if (valor !== undefined && valor !== null && valor !== "") {
            parametros.append(clave, valor);
        }
    }

    const respuesta = await fetch(
        `${URL_API}/consumibles/?${parametros.toString()}`,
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

/**
 * Crea un consumible en el nodo del usuario.
 *
 * @param {Object} datos - tipos_consumibles_id, nombre y cantidad (obligatorios);
 * marca_id, modelo, unidad_medida, obras_id, comentarios y talle (opcionales).
 * @returns {Promise<Object>} Estado HTTP y respuesta del backend.
 */
export async function crear_consumible(datos) {
    const respuesta = await fetch(`${URL_API}/consumibles/`, {
        method: "POST",
        credentials: "include",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(datos)
    });

    let resultado;

    try {
        resultado = await respuesta.json();
    } catch {
        resultado = {
            error: "El servidor devolvió una respuesta no válida."
        };
    }

    return {
        status: respuesta.status,
        resultado
    };
}

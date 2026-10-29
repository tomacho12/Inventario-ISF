import { URL_API } from "../configuracion.js";

/**
 * Obtiene las herramientas aplicando los filtros indicados.
 *
 * @param {Object} filtros - Parámetros de búsqueda.
 * @returns {Promise<Object>} Resultado de la consulta.
 */
export async function obtener_herramientas(filtros = {}) {
    const parametros = new URLSearchParams(filtros);

    const respuesta = await fetch(
        `${URL_API}/herramientas/?${parametros.toString()}`,
        { credentials: "include" }
    );

    if (!respuesta.ok) {
        throw new Error(
            `Error al obtener herramientas: HTTP ${respuesta.status}`
        );
    }

    return await respuesta.json();
}

/**
 * Registra una herramienta.
 *
 * @param {Object} datos - Datos de la herramienta.
 * @returns {Promise<Object>} Estado HTTP y respuesta del backend.
 */
export async function agregar_herramienta(datos) {
    const respuesta = await fetch(`${URL_API}/herramientas/crear`, {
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

/**
 * Obtiene el último número de serie para un tipo de herramienta.
 *
 * @param {number|string} id - ID del tipo de herramienta.
 * @returns {Promise<Object>} Última serie registrada.
 */
export async function obtener_serie_herramienta(id) {
    const respuesta = await fetch(
        `${URL_API}/herramientas/obtenerSerie/${id}`,
        { credentials: "include" }
    );

    let serie;

    try {
        serie = await respuesta.json();
    } catch {
        throw new Error("El servidor devolvió una respuesta no válida.");
    }

    if (!respuesta.ok) {
        throw new Error(
            serie.error || `Error al obtener la serie: HTTP ${respuesta.status}`
        );
    }

    return serie;
}

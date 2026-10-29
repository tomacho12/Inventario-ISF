
import { URL_API } from "../configuracion.js";

/**
 * Obtiene las herramientas aplicando los filtros indicados.
 *
 * @param {Object} filtros - Parámetros de búsqueda.
 * @returns {Promise<Object|Array>} Resultado de la consulta.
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
*Le pega al endpoint correspondiente a la creacion de herramienta en la db
*@param {object} -- Debe pasarse el objeto relacionado con el body que es requerido por el back
*
*@returns {estatus} -- Devuelve el estado de la consulta
*/
export async function agregar_herramienta(datos) {
    const respuesta = await fetch(`${URL_API}/herramientas/crear`, {
                method: 'POST',
                credentials: "include",
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(datos)
            }
        );

    const resultado = await respuesta.json();
    alert("Este es el resultado"+ JSON.stringify(resultado)) // Esto debe ser eliminado
    return {
        "status": respuesta.status,
        "resultado": resultado};
    
}

/** 
*Le pega al endpoint correspondiente a la obtencion del serial segun el tipo de  herramienta seleccionao
*@param {int} -- Debe pasarse un numero que haga referencia a un tipo de herramienta
*
*@returns {estatus} -- Devuelve el  ultimo numero de serie realacionado con el tipo de herramieta
*/
export async function obtener_serie_herramienta(id) {
    const respuesta = await fetch(`${URL_API}/herramientas/obtenerSerie/${id}`, {credentials: "include"});
    const serie = await respuesta.json()
    if (!respuesta.ok){
        return 
    }
    console.log(serie)
    return serie
}



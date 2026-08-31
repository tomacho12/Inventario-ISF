import { URL_API } from "../configuracion.js";

export async function obtener_herramientas(filtros){
    const parametros = new URLSearchParams(filtros);
    const respuesta = await fetch(`${URL_API}/herramientas?${parametros.toString()}`);
    const herramientas = await respuesta.json();
    console.log(herramientas)
    return herramientas;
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
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(datos)
            });

    const resultado = await respuesta.json();
    alert("Este es el resultado"+ JSON.stringify(resultado))
    return {
        "status": respuesta.status,
        "resultado": resultado};
    
}
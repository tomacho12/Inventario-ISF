import { URL_API } from "../configuracion.js";

export async function obtener_herramientas(filtros){
    const parametros = new URLSearchParams(filtros)
    const respuesta = await fetch(`${URL_API}/herramientas?${parametros.toString()}`);
    const herramientas = await respuesta.json();
    console.log(herramientas)
    return herramientas;
}


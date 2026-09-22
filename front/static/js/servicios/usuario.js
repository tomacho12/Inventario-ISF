import { URL_API } from "../configuracion.js";

export async function obtener_usuarios() {
    const respuesta = await fetch(`${URL_API}/usuarios/`,{credentials:"include"})
    const datos = await respuesta.json()
    console.log(datos)
    return datos
}
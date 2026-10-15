import { URL_API } from "../configuracion.js";

export async function obtener_usuarios() {
    const respuesta = await fetch(`${URL_API}/usuarios/`,{credentials:"include"})
    const datos = await respuesta.json()
    return datos
}

export async function obtener_usuario_logueado() {
    const respuesta = await fetch(`${URL_API}/usuarios/logueado`,{credentials:"include"})
    const datos = await respuesta.json()
    return datos
}
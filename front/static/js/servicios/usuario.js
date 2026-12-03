import { URL_API } from "../configuracion.js";
import { una_vez } from "./cache.js";

export async function obtener_usuarios() {
    const respuesta = await fetch(`${URL_API}/usuarios/`,{credentials:"include"})
    const datos = await respuesta.json()
    return datos
}

// Usuario logueado (una sola vez por página: lo usan la barra superior y el popup de movimientos)
export function obtener_usuario_logueado() {
    return una_vez("usuario_logueado", async () => {
        const respuesta = await fetch(`${URL_API}/usuarios/logueado`,{credentials:"include"})
        return await respuesta.json()
    });
}
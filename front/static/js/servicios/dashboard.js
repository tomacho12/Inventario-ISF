import { URL_API } from "../configuracion.js";

export async function obtener_resumenes() {
    const respuesta = await fetch(`${URL_API}/dashboard/resumenes`,{credentials: "include"});
    const datos_resumen = await respuesta.json();
    return (datos_resumen);
}

export async function obtener_previsualizacion_obras() {
    const respuesta = await fetch(`${URL_API}/dashboard/previsualizacionObras`,{credentials: "include"});
    const datos_prev_obras = await respuesta.json();
    return (datos_prev_obras);
}

export async function obtener_ultimos_movimientos() {
    const respuesta = await fetch(`${URL_API}/dashboard/ultimosMovimientos`,{credentials: "include"});
    const datos_prev_obras = await respuesta.json();
    return (datos_prev_obras);
}

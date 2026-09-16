import { URL_API } from "../configuracion.js";

export async function obtener_resumenes() {
    const respuesta = await fetch(`${URL_API}/resumenes`);
    const datos_resumen = await respuesta.json();
    return (datos_resumen);
}

export async function obtener_previsualizacion_obras() {
    const respuesta = await fetch(`${URL_API}/previsualizacionObras`);
    const datos_prev_obras = await respuesta.json();
    return (datos_prev_obras);
}

export async function obtener_ultimos_movimientos() {
    const respuesta = await fetch(`${URL_API}/ultimosMovimientos`);
    const datos_prev_obras = await respuesta.json();
    return (datos_prev_obras);
}

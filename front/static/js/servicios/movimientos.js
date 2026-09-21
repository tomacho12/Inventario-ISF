import { URL_API } from "../configuracion.js";

// Obtiene todos los movimientos 
export async function obtener_movimientos(){
    const respuesta = await fetch(`${URL_API}/movimientos/operaciones`);
    const movimientos =  await respuesta.json();
    console.log(movimientos)
    return movimientos;
};

export async function obtener_resumen_movimientos(){
    const respuesta = await fetch(`${URL_API}/movimientos/operaciones/resumen`);
    const movimientos =  await respuesta.json();
    console.log(movimientos)
    return movimientos;
};

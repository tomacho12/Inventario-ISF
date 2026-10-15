import { URL_API } from "../configuracion.js";

// Obtiene todos los movimientos 
export async function obtener_operaciones(filtros){
    const parametros = new URLSearchParams(filtros);
    const respuesta = await fetch(`${URL_API}/movimientos/operaciones?${parametros.toString()}`, {credentials:"include"});
    const movimientos =  await respuesta.json();
    return movimientos;
};

export async function obtener_resumen_movimientos(){
    const respuesta = await fetch(`${URL_API}/movimientos/operaciones/resumen`,{credentials:"include"});
    const movimientos =  await respuesta.json();
    return movimientos;
};

export async function obtener_herramientas_de_operaciones(id) {
    const respuesta = await fetch(`${URL_API}/movimientos/operaciones/${id}`, {credentials:"include"});
    const herramientas_en_la_operacion = await respuesta.json();
    console.log(herramientas_en_la_operacion)
    return herramientas_en_la_operacion
}


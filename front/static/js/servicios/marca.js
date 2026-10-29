import { URL_API } from "../configuracion.js";

// Obtiene las marcas 
export async function obtener_marca(){
    const respuesta = await fetch(`${URL_API}/marca`, {credentials: "include"});
    const marca =  await respuesta.json();
    console.log(marca)
    return marca;
};

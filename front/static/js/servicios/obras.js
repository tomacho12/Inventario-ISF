import { URL_API } from "../configuracion.js";

// Obtiene las todas las obras de nuestra base de datos
export async function obtener_obras(){
    const respuesta = await fetch(`${URL_API}/obras/`, {credentials: "include"});
    const obras =  await respuesta.json();
    return obras;
};


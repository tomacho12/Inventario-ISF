import { URL_API } from "../configuracion.js";

// Obtiene todos los estados de las herramientas
export async function obtener_estados() {
    const respuesta = await fetch(`${URL_API}/estados/`, {credentials: "include"});
    const estados = await respuesta.json();
    return estados;
}

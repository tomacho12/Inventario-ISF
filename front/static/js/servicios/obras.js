import { URL_API } from "../configuracion.js";

// Obtiene las obras del nodo del usuario logueado
export async function obtener_obras(){
    const respuesta = await fetch(`${URL_API}/obras/`, { credentials: "include" });

    if (!respuesta.ok) {
        throw new Error(`Error al obtener obras: HTTP ${respuesta.status}`);
    }

    return await respuesta.json();
};


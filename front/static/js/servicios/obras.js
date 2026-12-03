import { URL_API } from "../configuracion.js";
import { una_vez } from "./cache.js";

// Obtiene las obras del nodo del usuario logueado (una sola vez por página)
export function obtener_obras(){
    return una_vez("obras", async () => {
        const respuesta = await fetch(`${URL_API}/obras/`, { credentials: "include" });

        if (!respuesta.ok) {
            throw new Error(`Error al obtener obras: HTTP ${respuesta.status}`);
        }

        return await respuesta.json();
    });
};


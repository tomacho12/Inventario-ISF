import { URL_API } from "../configuracion.js";
import { una_vez } from "./cache.js";

// Obtiene todos los estados de las herramientas (una sola vez por página)
export function obtener_estados() {
    return una_vez("estados", async () => {
        const respuesta = await fetch(`${URL_API}/estados/`, { credentials: "include" });
        return await respuesta.json();
    });
}

import { URL_API } from "../configuracion.js";
import { una_vez } from "./cache.js";

// Obtiene las marcas (una sola vez por página).
// Con la barra final: sin ella el back responde con una redirección y son dos pedidos.
export function obtener_marca(){
    return una_vez("marcas", async () => {
        const respuesta = await fetch(`${URL_API}/marca/`, { credentials: "include" });
        return await respuesta.json();
    });
};

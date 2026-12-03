import { URL_API } from "../configuracion.js";
import { una_vez } from "./cache.js";

// Tipos de herramientas (una sola vez por página)
export function obtener_tipos_herramientas() {
    return una_vez("tipos_herramientas", async () => {
        const respuesta = await fetch(`${URL_API}/tiposherramientas/`, { credentials: "include" });
        return await respuesta.json();
    });
}
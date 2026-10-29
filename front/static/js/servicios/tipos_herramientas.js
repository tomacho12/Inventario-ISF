import { URL_API } from "../configuracion.js";

export async function obtener_tipos_herramientas() {
    const respuesta = await fetch(`${URL_API}/tiposherramientas/`);
    const tipos_de_herramientas = await respuesta.json();
    return tipos_de_herramientas;
}
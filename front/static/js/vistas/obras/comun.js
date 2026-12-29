import { URL_API } from "../../configuracion.js";

export const $ = (id) => document.getElementById(id);
export const nodo = (etiqueta, texto = "", clase = "") => {
    const e = document.createElement(etiqueta);
    e.textContent = texto;
    e.className = clase;
    return e;
};
export const pesos = (n) => n == null ? "Sin precio" : Number(n).toLocaleString("es-AR", { style: "currency", currency: "ARS" });
export const fecha = (f) => f ? new Date(f).toLocaleDateString("es-AR", { timeZone: "UTC" }) : "—";

export async function api(ruta, metodo = "GET", cuerpo) {
    const r = await fetch(`${URL_API}/obras${ruta}`, {
        method: metodo, credentials: "include",
        headers: cuerpo && { "Content-Type": "application/json" },
        body: cuerpo && JSON.stringify(cuerpo),
    });
    if (!r.ok) throw new Error((await r.json().catch(() => ({}))).error || `Error HTTP ${r.status}`);
    return r.json();
}

export const estado = (o) => o.fecha_fin && new Date(o.fecha_fin) < new Date() ? "Finalizada" : "Activa";

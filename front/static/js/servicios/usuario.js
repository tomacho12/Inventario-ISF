import { URL_API } from "../configuracion.js";
import { una_vez } from "./cache.js";

// Rol de administrador (tabla roles del seed)
export const ROL_ADMIN = 2;


async function leer(respuesta) {
    let resultado;
    try {
        resultado = await respuesta.json();
    } catch {
        resultado = { error: "El servidor devolvió una respuesta no válida." };
    }
    return { status: respuesta.status, resultado };
}


// Usuario logueado (una sola vez por página: lo usan la barra superior y el popup de movimientos)
export function obtener_usuario_logueado() {
    return una_vez("usuario_logueado", async () => {
        const respuesta = await fetch(`${URL_API}/usuarios/logueado`,{credentials:"include"})
        return await respuesta.json()
    });
}


export async function es_admin() {
    const usuario = await obtener_usuario_logueado();
    return usuario?.rol_id === ROL_ADMIN;
}


// Usuarios activos del nodo (id y nombre), para los filtros por colaborador
export function obtener_colaboradores() {
    return una_vez("colaboradores", async () => {
        const respuesta = await fetch(`${URL_API}/usuarios/colaboradores`, { credentials: "include" });
        return await respuesta.json();
    });
}


// ---- Gestión de usuarios (solo administradores) ----

export async function obtener_usuarios() {
    return leer(await fetch(`${URL_API}/usuarios/`, { credentials: "include" }));
}


export async function obtener_opciones_usuarios() {
    return leer(await fetch(`${URL_API}/usuarios/opciones`, { credentials: "include" }));
}


export async function crear_usuario(datos) {
    return leer(await fetch(`${URL_API}/usuarios/`, {
        method: "POST",
        credentials: "include",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(datos),
    }));
}


export async function actualizar_usuario(id, datos) {
    return leer(await fetch(`${URL_API}/usuarios/${id}`, {
        method: "PUT",
        credentials: "include",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(datos),
    }));
}


// Nodo en el que opera un administrador (el back responde con un token nuevo)
export async function elegir_nodo_de_trabajo(nodo_id) {
    return leer(await fetch(`${URL_API}/usuarios/nodo-de-trabajo`, {
        method: "POST",
        credentials: "include",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ nodo_id }),
    }));
}

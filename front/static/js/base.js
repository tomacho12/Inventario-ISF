import { obtener_usuario_logueado, obtener_opciones_usuarios, elegir_nodo_de_trabajo, ROL_ADMIN } from "./servicios/usuario.js"
import { cerrar_sesion } from "./servicios/login.js"
import { limpiar_cache } from "./servicios/cache.js"


export async function cargar_perfil() {
    const usuario = document.getElementById("seccion-usuario")
    const span_usuario = document.createElement("span")
    span_usuario.innerText = ""
    const dato_usuario_logueado = await obtener_usuario_logueado()
    span_usuario.innerText = `${dato_usuario_logueado["nombre"]} ${dato_usuario_logueado["apellido"]}`

    usuario.insertBefore(span_usuario, document.getElementById("boton-cerrar-sesion"))

    // La sección Usuarios solo se muestra a administradores (el back igual lo controla)
    document.getElementById("enlace-usuarios").hidden = dato_usuario_logueado["rol_id"] !== ROL_ADMIN

    if (dato_usuario_logueado["rol_id"] === ROL_ADMIN) {
        cargar_selector_nodo(dato_usuario_logueado["nodo_trabajo_id"])
    }
}


// El administrador puede operar en cualquier nodo: al elegir otro, el back le da
// un token nuevo con ese nodo y se recarga la página (sin la cache del nodo anterior)
async function cargar_selector_nodo(nodo_trabajo_id) {
    const { status, resultado } = await obtener_opciones_usuarios()
    if (status !== 200) return

    const select = document.getElementById("selector-nodo")
    resultado.nodos.forEach(nodo => select.add(new Option(nodo.nombre, nodo.id)))
    select.value = nodo_trabajo_id
    document.getElementById("contenedor-selector-nodo").hidden = false

    select.addEventListener("change", async () => {
        select.disabled = true
        const { status, resultado } = await elegir_nodo_de_trabajo(Number(select.value))
        if (status !== 200) {
            alert(resultado?.error || "No se pudo cambiar de nodo.")
            select.value = nodo_trabajo_id
            select.disabled = false
            return
        }
        limpiar_cache()
        window.location.reload()
    })
}

// Cerrar sesión: borra la cookie (en el back), lo guardado en el navegador y vuelve al login
document.getElementById("boton-cerrar-sesion").addEventListener("click", async () => {
    try {
        await cerrar_sesion()
    } finally {
        limpiar_cache()
        window.location.href = "/"
    }
})

// Menú lateral en pantallas chicas
const boton_menu = document.getElementById("boton-menu")
const alternar_menu = (abierto) => {
    document.body.classList.toggle("menu-abierto", abierto)
    boton_menu.setAttribute("aria-expanded", abierto)
}
boton_menu.addEventListener("click", () => alternar_menu(true))
document.getElementById("fondo-menu").addEventListener("click", () => alternar_menu(false))
document.addEventListener("keydown", (evento) => { if (evento.key === "Escape") alternar_menu(false) })

cargar_perfil()

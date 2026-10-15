import { obtener_usuario_logueado } from "./servicios/usuario.js"


export async function cargar_perfil() {
    const usuario = document.getElementById("seccion-usuario")
    const span_usuario = document.createElement("span")
    span_usuario.innerText = ""
    const dato_usuario_logueado = await obtener_usuario_logueado()
    console.log(dato_usuario_logueado)
    span_usuario.innerText = `${dato_usuario_logueado["nombre"]} ${dato_usuario_logueado["apellido"]}`

    usuario.append(span_usuario)
}
cargar_perfil()
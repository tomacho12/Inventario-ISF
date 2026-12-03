import { URL_API } from "../configuracion.js";


export async function inicio_sesion(email_ingresado,password) {
    const respuesta = await fetch(`${URL_API}/`, 
        { method : "POST",
         headers : {"Content-Type": "application/json"},
         credentials: "include",
         body : JSON.stringify({
            "email": email_ingresado,
            "password": password
         }
        )});

    // La vista decide qué hacer (limpiar la caché y entrar, o mostrar el error)
    return respuesta;
}


// Cierra la sesión: el back borra la cookie del token
export async function cerrar_sesion() {
    return await fetch(`${URL_API}/logout`, { method: "POST", credentials: "include" });
}

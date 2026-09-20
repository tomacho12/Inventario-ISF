import { URL_API } from "../configuracion.js";


export async function inicio_sesion(email_ingresado,password) {
    console.log(email_ingresado + " " + password)
    const respuesta = await fetch(`${URL_API}/`, 
        { method : "POST",
         headers : {"Content-Type": "application/json"},
         credentials: "include",
         body : JSON.stringify({
            "email": email_ingresado,
            "password": password
         }
        )});

    
    if (respuesta.ok) {
        window.location.href = "/dashboard";
    };
    
    return respuesta;
}
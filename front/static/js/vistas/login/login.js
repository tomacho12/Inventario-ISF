import { inicio_sesion } from "../../servicios/login.js";
import { limpiar_cache } from "../../servicios/cache.js";

async function enviar_datos() {

    const formulario = document.getElementById("formulario-login");

    formulario.addEventListener("submit", async (evento) => {

        evento.preventDefault();

        const datos_login = new FormData(formulario);
        const datos = Object.fromEntries(datos_login.entries());

        const respuesta = await inicio_sesion(
            datos["email"],
            datos["password"]
        );

        if (!respuesta.ok) {
            alert("Error al ingresar. Intente nuevamente");
            return;
        }

        // Lo guardado era del usuario anterior (por ejemplo, obras de otro nodo)
        limpiar_cache();
        window.location.href = "/dashboard";
    });
}

enviar_datos();
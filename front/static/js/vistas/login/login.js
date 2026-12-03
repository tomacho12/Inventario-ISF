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

        const mensaje_error = document.getElementById("mensaje-error");

        if (!respuesta.ok) {
            // El back explica el motivo: credenciales incorrectas, usuario desactivado...
            const resultado = await respuesta.json().catch(() => ({}));
            mensaje_error.textContent = resultado.error || "Error al ingresar. Intentá nuevamente.";
            return;
        }

        mensaje_error.textContent = "";

        // Lo guardado era del usuario anterior (por ejemplo, obras de otro nodo)
        limpiar_cache();
        window.location.href = "/dashboard";
    });
}

enviar_datos();
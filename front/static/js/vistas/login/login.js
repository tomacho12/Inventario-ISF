import { inicio_sesion } from "../../servicios/login.js";

async function enviar_datos() {

    const formulario = document.getElementById("formulario-login");

    formulario.addEventListener("submit", async (evento) => {

        evento.preventDefault();

        const datos_login = new FormData(formulario);
        const datos = Object.fromEntries(datos_login.entries());

        console.log(datos)

        const respuesta = await inicio_sesion(
            datos["email"],
            datos["password"]
        );

        if (!respuesta.ok) {
            alert("Error al ingresar. Intente nuevamente");
            return;
        }

        window.location.href = "/dashboard";
    });
}

enviar_datos();
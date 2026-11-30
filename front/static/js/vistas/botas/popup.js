import { obtener_obras } from "../../servicios/obras.js";
import { obtener_marca } from "../../servicios/marca.js";
import { configurar_select_simple } from "../../componentes/filtro_select.js";

/**
 * Configura el popup "Agregar botas": abrirlo, cerrarlo y llenar
 * los selects de marca y obra.
 *
 * Guardar todavía no está disponible: falta el endpoint para crear
 * consumibles (POST /consumibles/).
 */
export async function configurar_popup_botas() {
    const popup = document.getElementById("popup-bota");
    const formulario = document.getElementById("formulario-bota");

    const abrir = () => popup.classList.remove("oculto");
    const cerrar = () => {
        popup.classList.add("oculto");
        formulario.reset();
    };

    document.getElementById("boton-agregar-bota").addEventListener("click", abrir);
    document.getElementById("cerrar-popup").addEventListener("click", cerrar);
    document.getElementById("boton-cancelar").addEventListener("click", cerrar);

    formulario.addEventListener("submit", function (evento) {
        evento.preventDefault();
    });

    await Promise.all([
        configurar_select_simple({ idSelect: "marca_id", obtenerOpciones: obtener_marca, campoTexto: "nombre" }),
        configurar_select_simple({ idSelect: "obra_id", obtenerOpciones: obtener_obras, campoTexto: "nombre" }),
    ]);
}

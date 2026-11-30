import { obtener_obras } from "../../servicios/obras.js";
import { obtener_marca } from "../../servicios/marca.js";

/**
 * Llena un select con una lista de objetos del back.
 */
function llenar_select(select, datos, clave_texto) {
    datos.forEach(function (dato) {
        const opcion = document.createElement("option");
        opcion.value = dato.id;
        opcion.textContent = dato[clave_texto];
        select.append(opcion);
    });
}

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

    const [marcas, obras] = await Promise.all([obtener_marca(), obtener_obras()]);
    llenar_select(document.getElementById("marca_id"), marcas, "nombre");
    llenar_select(document.getElementById("obra_id"), obras, "nombre");
}

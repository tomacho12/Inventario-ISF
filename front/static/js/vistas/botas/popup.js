import { obtener_obras } from "../../servicios/obras.js";
import { obtener_marca } from "../../servicios/marca.js";
import { crear_consumible } from "../../servicios/consumibles.js";
import { configurar_select_simple } from "../../componentes/filtro_select.js";

// Las botas se guardan como consumibles de tipo "Calzado de Seguridad"
const NOMBRE_BOTA = "Bota de seguridad";
const UNIDAD_BOTA = "par";

/**
 * Arma el cuerpo del alta a partir del formulario.
 *
 * @param {HTMLFormElement} formulario
 * @param {number} id_tipo_calzado
 * @returns {Object} Datos para POST /consumibles/
 */
function datos_del_formulario(formulario, id_tipo_calzado) {
    const campos = new FormData(formulario);
    const texto = (nombre) => (campos.get(nombre) || "").trim() || null;
    const numero = (nombre) => (campos.get(nombre) ? Number(campos.get(nombre)) : null);

    return {
        tipos_consumibles_id: id_tipo_calzado,
        nombre: NOMBRE_BOTA,
        unidad_medida: UNIDAD_BOTA,
        marca_id: numero("marca_id"),
        modelo: texto("modelo"),
        talle: texto("talle"),
        cantidad: numero("cantidad"),
        obras_id: numero("obra_id"),
    };
}

/**
 * Configura el popup "Agregar botas": abrirlo, cerrarlo, llenar los
 * selects de marca y obra, y guardar la bota.
 *
 * @param {number} id_tipo_calzado - Id del tipo de consumible de las botas.
 * @param {Function} al_guardar - Se llama después de guardar correctamente.
 */
export async function configurar_popup_botas(id_tipo_calzado, al_guardar = () => {}) {
    const popup = document.getElementById("popup-bota");
    const formulario = document.getElementById("formulario-bota");
    const mensaje_error = document.getElementById("mensaje-error-bota");
    const boton_guardar = formulario.querySelector(".boton-guardar");

    const mostrar_error = (texto) => {
        mensaje_error.textContent = texto;
        mensaje_error.hidden = !texto;
    };

    const abrir = () => popup.classList.remove("oculto");
    const cerrar = () => {
        popup.classList.add("oculto");
        formulario.reset();
        mostrar_error("");
    };

    document.getElementById("boton-agregar-bota").addEventListener("click", abrir);
    document.getElementById("cerrar-popup").addEventListener("click", cerrar);
    document.getElementById("boton-cancelar").addEventListener("click", cerrar);

    formulario.addEventListener("submit", async function (evento) {
        evento.preventDefault();
        mostrar_error("");
        boton_guardar.disabled = true;

        try {
            const respuesta = await crear_consumible(datos_del_formulario(formulario, id_tipo_calzado));

            if (respuesta.status !== 201) {
                mostrar_error(respuesta.resultado?.error || "No se pudo guardar la bota.");
                return;
            }

            cerrar();
            al_guardar(respuesta.resultado);

            // Si ya había stock igual en esa obra, el alta se sumó ahí en vez de crear una fila nueva
            if (respuesta.resultado.sumado) {
                alert(`Ya había stock igual en esa obra: se sumó la cantidad y ahora hay ${respuesta.resultado.cantidad}.`);
            }
        } catch (error) {
            console.error("Error al guardar la bota:", error);
            mostrar_error("No se pudo conectar con el servidor.");
        } finally {
            boton_guardar.disabled = false;
        }
    });

    await Promise.all([
        configurar_select_simple({ idSelect: "marca_id", obtenerOpciones: obtener_marca, campoTexto: "nombre" }),
        configurar_select_simple({ idSelect: "obra_id", obtenerOpciones: obtener_obras, campoTexto: "nombre" }),
    ]);
}

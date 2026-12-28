import { obtener_obras } from "../../servicios/obras.js";
import { obtener_marca } from "../../servicios/marca.js";
import { crear_consumible } from "../../servicios/consumibles.js";
import { obtener_tipos_consumibles } from "../../servicios/tipos_consumibles.js";
import { configurar_select_simple } from "../../componentes/filtro_select.js";

/**
 * Llena el select de tipos marcando cuáles son de protección personal,
 * para mostrar el campo Talle solo en esos.
 */
async function cargar_tipos(select) {
    const tipos = await obtener_tipos_consumibles();

    tipos.forEach(tipo => {
        const opcion = document.createElement("option");
        opcion.value = tipo.id;
        opcion.textContent = tipo.tipo;
        opcion.dataset.proteccion = tipo.es_proteccion ? "1" : "0";
        select.append(opcion);
    });
}


function datos_del_formulario(formulario) {
    const campos = new FormData(formulario);
    const texto = (nombre) => (campos.get(nombre) || "").trim() || null;
    const numero = (nombre) => (campos.get(nombre) ? Number(campos.get(nombre)) : null);

    return {
        tipos_consumibles_id: numero("tipos_consumibles_id"),
        nombre: texto("nombre"),
        marca_id: numero("marca_id"),
        modelo: texto("modelo"),
        talle: texto("talle"),
        cantidad: numero("cantidad"),
        unidad_medida: texto("unidad_medida"),
        obras_id: numero("obras_id"),
        precio: numero("precio"),
    };
}


/**
 * Configura el popup "Agregar consumible": abrir, cerrar, llenar los
 * selects, mostrar el talle solo para protección personal y guardar.
 *
 * @param {Function} al_guardar - Se llama después de guardar correctamente.
 */
export async function configurar_popup_consumibles(al_guardar = () => {}) {
    const popup = document.getElementById("popup-consumible");
    const formulario = document.getElementById("formulario-consumible");
    const mensaje_error = document.getElementById("mensaje-error-consumible");
    const boton_guardar = formulario.querySelector(".boton-guardar");
    const select_tipo = document.getElementById("tipos_consumibles_id");
    const campo_talle = document.getElementById("campo-talle");
    const input_talle = document.getElementById("talle");

    const mostrar_error = (texto) => {
        mensaje_error.textContent = texto;
        mensaje_error.hidden = !texto;
    };

    const actualizar_talle = () => {
        const es_proteccion = select_tipo.selectedOptions[0]?.dataset.proteccion === "1";
        campo_talle.hidden = !es_proteccion;
        if (!es_proteccion) {
            input_talle.value = "";
        }
    };

    const abrir = () => popup.classList.remove("oculto");
    const cerrar = () => {
        popup.classList.add("oculto");
        formulario.reset();
        actualizar_talle();
        mostrar_error("");
    };

    document.getElementById("boton-agregar-consumible").addEventListener("click", abrir);
    document.getElementById("cerrar-popup").addEventListener("click", cerrar);
    document.getElementById("boton-cancelar").addEventListener("click", cerrar);
    select_tipo.addEventListener("change", actualizar_talle);

    formulario.addEventListener("submit", async function (evento) {
        evento.preventDefault();
        mostrar_error("");
        boton_guardar.disabled = true;

        try {
            const respuesta = await crear_consumible(datos_del_formulario(formulario));

            if (respuesta.status !== 201) {
                mostrar_error(respuesta.resultado?.error || "No se pudo guardar el consumible.");
                return;
            }

            cerrar();
            al_guardar(respuesta.resultado);

            // Si ya había stock igual en esa obra, el alta se sumó ahí en vez de crear una fila nueva
            if (respuesta.resultado.sumado) {
                alert(`Ya había stock igual en esa obra: se sumó la cantidad y ahora hay ${respuesta.resultado.cantidad}.`);
            }
        } catch (error) {
            console.error("Error al guardar el consumible:", error);
            mostrar_error("No se pudo conectar con el servidor.");
        } finally {
            boton_guardar.disabled = false;
        }
    });

    await Promise.all([
        cargar_tipos(select_tipo),
        configurar_select_simple({ idSelect: "marca_id", obtenerOpciones: obtener_marca, campoTexto: "nombre" }),
        configurar_select_simple({ idSelect: "obras_id", obtenerOpciones: obtener_obras, campoTexto: "nombre" }),
    ]);
}

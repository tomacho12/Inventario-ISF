
import { cerra_ventana, generar_numero_serie } from "../../utilidades.js";
import { configurar_popup_filtro_herramientas } from "./filtropopup.js";
import {
    agregar_herramienta,
    obtener_serie_herramienta
} from "../../servicios/herramientas.js";

/**
 * Configura la apertura, el cierre y el alta de herramientas.
 *
 * @param {Function} alCrear - Acción que se ejecuta después de crear
 * una herramienta correctamente.
 */
export function configurar_popup_crear_herramienta(alCrear = () => {}) {
    const boton_abrir = document.getElementById("boton-crear");
    const boton_cerrar = document.getElementById("boton-cerrar");
    const popup = document.getElementById("popup-crear-herramienta");
    const select_tipo_herramienta = document.getElementById("herramienta_popup");

    if (!boton_abrir || !boton_cerrar || !popup || !select_tipo_herramienta) {
        console.error("No se encontraron los elementos del popup de herramientas.");
        return;
    }

    let opciones_configuradas = false;

    boton_abrir.addEventListener("click", async () => {
        popup.showModal();

        if (!opciones_configuradas) {
            try {
                await configurar_popup_filtro_herramientas();
                opciones_configuradas = true;
            } catch (error) {
                console.error("Error al cargar las opciones del formulario:", error);
                alert("No se pudieron cargar las opciones del formulario.");
            }
        }
    });

    cerra_ventana(boton_cerrar, popup);

    select_tipo_herramienta.addEventListener("change", async () => {
        const tipo_seleccionado = select_tipo_herramienta.value;
        const input_serie = document.getElementById("serie");

        input_serie.value = "";

        if (!tipo_seleccionado) {
            return;
        }

        try {
            const respuesta = await obtener_serie_herramienta(tipo_seleccionado);
            const ultimo_serial = respuesta?.ultimo_serial;

            if (!ultimo_serial) {
                alert(
                    "No hay una serie anterior para este tipo de herramienta. " +
                    "Hay que definir su prefijo antes de generar la primera serie."
                );
                return;
            }

            input_serie.value = generar_numero_serie(ultimo_serial);
        } catch (error) {
            console.error("Error al generar el número de serie:", error);
            alert("No se pudo obtener el último número de serie.");
        }
    });

    configurar_alta_herramienta(popup, alCrear);
}

/**
 * Configura el envío del formulario de alta.
 *
 * @param {HTMLDialogElement} popup
 * @param {Function} alCrear
 */
function configurar_alta_herramienta(popup, alCrear) {
    const formulario = document.getElementById("formulario-crear-herramienta");

    if (!formulario) {
        console.error("No se encontró el formulario de alta de herramientas.");
        return;
    }

    formulario.addEventListener("submit", async (evento) => {
        evento.preventDefault();

        const boton_guardar = formulario.querySelector(
            'button[type="submit"]'
        );

        try {
            const formdatos = new FormData(formulario);
            const datos = Object.fromEntries(formdatos.entries());

            // El datalist muestra el nombre, pero el backend necesita el ID.
            const campo_marca = document.getElementById("marca");
            const datalist_marcas = document.getElementById("marca_id");

            const opcion_marca = Array.from(datalist_marcas.options).find(
                opcion => opcion.value === campo_marca.value.trim()
            );

            if (!opcion_marca) {
                alert("Seleccioná una marca válida de la lista.");
                campo_marca.focus();
                return;
            }

            datos.marca_id = Number(opcion_marca.dataset.id);

            // Los identificadores deben enviarse como números.
            for (const campo of [
                "tipos_herramientas_id",
                "estados_id",
                "obras_id"
            ]) {
                datos[campo] = Number(datos[campo]);

                if (!Number.isInteger(datos[campo]) || datos[campo] <= 0) {
                    alert("Seleccioná un tipo de herramienta, estado y destino válidos.");
                    return;
                }
            }

            if (!Number.isInteger(datos.marca_id) || datos.marca_id <= 0) {
                alert("Seleccioná una marca válida.");
                return;
            }

            if (!datos.serie.trim()) {
                alert("No se pudo generar el número de serie.");
                return;
            }

            // Los campos opcionales vacíos se envían como null.
            datos.fecha_compra = datos.fecha_compra || null;

            if (datos.valor.trim() === "") {
                datos.valor = null;
            } else {
                datos.valor = Number(datos.valor);

                if (!Number.isFinite(datos.valor)) {
                    alert("Ingresá un valor numérico válido.");
                    return;
                }
            }

            if (boton_guardar) {
                boton_guardar.disabled = true;
            }

            const respuesta = await agregar_herramienta(datos);

            if (respuesta.status !== 200) {
                const mensaje = respuesta.resultado?.error
                    || "No se pudo registrar la herramienta.";

                alert(mensaje);
                console.error("Error del backend:", respuesta.resultado);
                return;
            }

            formulario.reset();
            popup.close();
            alCrear();

            alert("Herramienta registrada correctamente.");
        } catch (error) {
            console.error("Error al registrar la herramienta:", error);
            alert("Ocurrió un error al intentar registrar la herramienta.");
        } finally {
            if (boton_guardar) {
                boton_guardar.disabled = false;
            }
        }
    });
}

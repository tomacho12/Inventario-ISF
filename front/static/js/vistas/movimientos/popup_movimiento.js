import {abrir_ventana,cerra_ventana} from "../../utilidades.js";
import { configurar_select_simple } from "../../componentes/filtro_select.js";
import { obtener_obras } from "../../servicios/obras.js";
import { obtener_usuario_logueado } from "../../servicios/usuario.js";
import {cargar_herramientas_obra,configurar_busqueda_herramientas,configurar_paginacion_herramientas} from "./selector_herramientas_movimiento.js";
import { registrar_movimiento } from "../../servicios/movimientos.js";
import {obtener_elementos_seleccionados,reiniciar_selector_herramientas} from "./selector_herramientas_movimiento.js";
/**
 * Configura los selectores de origen y destino.
 */
async function configurar_filtros() {
    await configurar_select_simple({
        idSelect: "campo-origen",
        obtenerOpciones: obtener_obras,
        campoTexto: "nombre"
    });

    await configurar_select_simple({
        idSelect: "campo-destino",
        obtenerOpciones: obtener_obras,
        campoTexto: "nombre"
    });
}

/**
 * Completa el campo con el usuario que inició sesión.
 */
async function insertar_colaborador() {
    const input = document.getElementById("campo-colaborador");
    const usuario = await obtener_usuario_logueado();

    input.value = `${usuario.nombre} ${usuario.apellido}`;
}

/**
 * Configura los eventos y la apertura del popup.
 */
export async function configurar_popup_movimiento() {
    const formulario = document.getElementById("formulario-movimiento");

    formulario.addEventListener(
        "submit",
        registrar_formulario_movimiento
    );
    
    const boton_nuevo = document.getElementById(
        "boton-nuevo-movimiento"
    );

    const boton_cerrar = document.getElementById(
        "boton-cerrar-popup-movimiento"
    );

    const boton_cancelar = document.getElementById(
        "boton-cancelar-movimiento"
    );

    const popup = document.getElementById("popup-crear-movimiento");
    const select_origen = document.getElementById("campo-origen");

    abrir_ventana(boton_nuevo, popup);
    cerra_ventana(boton_cerrar, popup);
    cerra_ventana(boton_cancelar, popup);

    await configurar_filtros();
    await insertar_colaborador();

    configurar_busqueda_herramientas();
    configurar_paginacion_herramientas()

    select_origen.addEventListener("change", async () => {
        await cargar_herramientas_obra(select_origen.value);
    });

    popup.addEventListener("close", () => {
    document.getElementById("formulario-movimiento").reset();
    reiniciar_selector_herramientas();
    insertar_colaborador();
    });
}

/**
 * Valida y registra la operación de movimiento.
 */
async function registrar_formulario_movimiento(evento) {
    evento.preventDefault();

    const formulario = evento.currentTarget;
    const popup = document.getElementById("popup-crear-movimiento");
    const boton_registrar = document.getElementById(
        "boton-registrar-movimiento"
    );

    const origen = document.getElementById("campo-origen").value;
    const destino = document.getElementById("campo-destino").value;
    const motivo = document.getElementById("campo-motivo").value;
    const comentario = document.getElementById("campo-comentario").value;

    const herramientas = obtener_elementos_seleccionados();

    if (!origen || !destino || !motivo) {
        alert("Completá el origen, el destino y el motivo.");
        return;
    }

    if (origen === destino) {
        alert("El origen y el destino deben ser diferentes.");
        return;
    }

    if (herramientas.length === 0) {
        alert("Agregá al menos una herramienta al movimiento.");
        return;
    }

    const datos = {
        ubicacion_origen: Number(origen),
        ubicacion_destino: Number(destino),
        motivo,
        comentario: comentario.trim(),
        elementos: herramientas.map(herramienta => ({
            tipo: "herramienta",
            id: herramienta.id
        }))
    };

    try {
        boton_registrar.disabled = true;

        await registrar_movimiento(datos);

        alert("Movimiento registrado correctamente.");

        popup.close();

        // Avisa a la vista que debe actualizar las operaciones.
        document.dispatchEvent(
            new CustomEvent("movimientos:actualizar")
        );
    } catch (error) {
        console.error("Error al registrar el movimiento:", error);
        alert(error.message || "Ocurrió un error al registrar el movimiento.");
    } finally {
        boton_registrar.disabled = false;
    }
}
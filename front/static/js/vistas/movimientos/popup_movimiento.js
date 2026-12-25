import { configurar_escaner } from "./escaner_qr.js";
import {abrir_ventana,cerra_ventana} from "../../utilidades.js";
import { configurar_select_simple } from "../../componentes/filtro_select.js";
import { obtener_obras } from "../../servicios/obras.js";
import { obtener_usuario_logueado } from "../../servicios/usuario.js";
import { registrar_movimiento } from "../../servicios/movimientos.js";
import {
    cargar_elementos_obra,
    configurar_busqueda,
    configurar_paginacion,
    configurar_pestanas,
    obtener_elementos_seleccionados,
    obtener_rotas,
    reiniciar_selector
} from "./selector_elementos_movimiento.js";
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
 * En una baja no hay destino: se oculta el destino y se pide el tipo de baja.
 */
function configurar_motivo_baja() {
    const motivo = document.getElementById("campo-motivo");
    const contenedor_destino = document.getElementById("contenedor-destino");
    const destino = document.getElementById("campo-destino");
    const contenedor_estado = document.getElementById("contenedor-estado-baja");

    const actualizar = () => {
        const es_baja = motivo.value === "Baja";
        contenedor_destino.hidden = es_baja;
        destino.required = !es_baja;
        contenedor_estado.hidden = !es_baja;
        if (es_baja) destino.value = "";
    };

    motivo.addEventListener("change", actualizar);
    document.getElementById("popup-crear-movimiento").addEventListener("close", actualizar);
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

    configurar_busqueda();
    configurar_paginacion();
    configurar_pestanas();

    configurar_motivo_baja();
    configurar_escaner(popup);

    select_origen.addEventListener("change", async () => {
        await cargar_elementos_obra(select_origen.value);
    });

    popup.addEventListener("close", () => {
    document.getElementById("formulario-movimiento").reset();
    reiniciar_selector();
    insertar_colaborador();
    });
}

/**
 * Valida y registra el movimiento.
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
    const estado_baja = document.getElementById("campo-estado-baja").value;
    const comentario = document.getElementById("campo-comentario").value;

    const elementos = obtener_elementos_seleccionados();
    const es_baja = motivo === "Baja";
    const hay_herramientas = elementos.some(elemento => elemento.tipo === "herramienta");

    if (!origen || !motivo || (!es_baja && !destino)) {
        alert(es_baja ? "Completá el origen y el motivo." : "Completá el origen, el destino y el motivo.");
        return;
    }

    if (!es_baja && origen === destino) {
        alert("El origen y el destino deben ser diferentes.");
        return;
    }

    if (elementos.length === 0) {
        alert("Agregá al menos una herramienta o un consumible al movimiento.");
        return;
    }

    if (es_baja && hay_herramientas && !estado_baja) {
        alert("Indicá el tipo de baja de las herramientas (perdida, robada o rota).");
        return;
    }

    const datos = {
        ubicacion_origen: Number(origen),
        ubicacion_destino: es_baja ? null : Number(destino),
        motivo,
        comentario: comentario.trim(),
        elementos
    };

    if (es_baja && hay_herramientas) {
        datos.estado_baja = estado_baja;
    }

    if (!es_baja) {
        Object.assign(datos, obtener_rotas());
    }

    try {
        boton_registrar.disabled = true;

        await registrar_movimiento(datos);

        alert("Movimiento registrado correctamente.");

        popup.close();

        // Avisa a la vista que debe actualizar los movimientos.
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
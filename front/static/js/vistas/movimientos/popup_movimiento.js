import { abrir_ventana, agregar_datos, cerra_ventana, crear_cabecera } from "../../utilidades.js"
import { configurar_select_simple } from "../../componentes/filtro_select.js";
import { obtener_obras } from "../../servicios/obras.js";
import { obtener_usuario_logueado } from "../../servicios/usuario.js";
import { obtener_herramientas } from "../../servicios/herramientas.js";
import { COLUMNAS_HERRAMIENTAS, CLAVES_HERRAMIENTAS} from "../../configuracion.js";

const DATOS_OPERACION = {}

export async function filtros() {
    configurar_select_simple({
        idSelect: "campo-origen",
        obtenerOpciones: obtener_obras,
        campoTexto: "nombre"
    });

    configurar_select_simple({
        idSelect: "campo-destino",
        obtenerOpciones: obtener_obras,
        campoTexto: "nombre"
    });
}
/**
 * Toma el usuario que se logeó y lo agrega al formulario de movimiento
 */
export async function insertar_colaborador() {
    const input_colaborador = document.getElementById("campo-colaborador")
    const datos_usuario = await obtener_usuario_logueado()
    input_colaborador.value = `${datos_usuario["nombre"]} ${datos_usuario["apellido"]}`

}

export async function solapa_herramientas() {
    const contenedor_elementos_disponibles = document.getElementById("contenedor-elementos-disponibles");
    const herramientas = obtener_herramientas()
}


export async function configurar_popup_movimiento() {
    
    const boton_nuevo_movimiento = document.getElementById("boton-nuevo-movimiento")
    const boton_cerrar_popup = document.getElementById("boton-cerrar-popup-movimiento")
    const pop = document.getElementById("popup-crear-movimiento")
    
    abrir_ventana(boton_nuevo_movimiento,pop)
    cerra_ventana(boton_cerrar_popup,pop)

    await filtros()
    await insertar_colaborador()

    const select_obra_origen = document.getElementById("campo-origen")
    select_obra_origen.addEventListener("change", async function(){
        DATOS_OPERACION["obra_origen"] = select_obra_origen.value
    })

    const select_obra_destino = document.getElementById("campo-destino")
    select_obra_destino.addEventListener("change", async function () {
        DATOS_OPERACION["obra_destino"] = select_obra_destino.value
    })
}


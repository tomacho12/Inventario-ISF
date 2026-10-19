import { obtener_herramientas } from "../../servicios/herramientas.js";
import {mostrar_mensaje,renderizar_herramientas_disponibles,renderizar_elementos_agregados} from "./vista_elementos_movimiento.js";

let herramientas_disponibles = [];
let herramientas_seleccionadas = [];
let texto_busqueda = "";

/**
 * Obtiene los elementos seleccionados para la operación.
 */
export function obtener_elementos_seleccionados() {
    return [...herramientas_seleccionadas];
}

/**
 * Actualiza la lista de herramientas disponibles.
 */
function actualizar_vista_disponibles() {
    const contenedor = document.getElementById(
        "lista-elementos-disponibles"
    );

    renderizar_herramientas_disponibles(
        contenedor,
        herramientas_disponibles,
        herramientas_seleccionadas,
        texto_busqueda,
        agregar_herramienta
    );
}

/**
 * Actualiza la lista de herramientas seleccionadas.
 */
function actualizar_vista_agregados() {
    const contenedor = document.getElementById("elementos-agregados");
    const contador = document.getElementById(
        "cantidad-elementos-agregados"
    );

    renderizar_elementos_agregados(
        contenedor,
        contador,
        herramientas_seleccionadas,
        quitar_herramienta
    );
}

/**
 * Agrega una herramienta a la selección.
 */
function agregar_herramienta(herramienta) {
    const ya_agregada = herramientas_seleccionadas.some(
        seleccionada => seleccionada.id === herramienta.id
    );

    if (ya_agregada) return;

    herramientas_seleccionadas.push(herramienta);

    actualizar_vista_disponibles();
    actualizar_vista_agregados();
}

/**
 * Quita una herramienta de la selección.
 */
function quitar_herramienta(id) {
    herramientas_seleccionadas = herramientas_seleccionadas.filter(
        herramienta => herramienta.id !== id
    );

    actualizar_vista_disponibles();
    actualizar_vista_agregados();
}

/**
 * Carga las herramientas pertenecientes a la obra seleccionada.
 */
export async function cargar_herramientas_obra(id_obra) {
    const contenedor = document.getElementById(
        "lista-elementos-disponibles"
    );

    herramientas_disponibles = [];
    herramientas_seleccionadas = [];
    actualizar_vista_agregados();

    if (!id_obra) {
        mostrar_mensaje(contenedor, "Seleccioná una obra de origen.");
        return;
    }

    mostrar_mensaje(contenedor, "Cargando herramientas...");

    try {
        const resultado = await obtener_herramientas({
            pagina: 1,
            obra: id_obra
        });

        herramientas_disponibles = resultado.datos;

        actualizar_vista_disponibles();
    } catch (error) {
        console.error("Error al cargar herramientas:", error);

        mostrar_mensaje(
            contenedor,
            "No se pudieron cargar las herramientas."
        );
    }
}

/**
 * Configura el campo de búsqueda del selector.
 */
export function configurar_busqueda_herramientas() {
    const buscador = document.getElementById("buscador-elementos");

    buscador.addEventListener("input", () => {
        texto_busqueda = buscador.value;
        actualizar_vista_disponibles();
    });
}

/**
 * Reinicia el selector para una nueva operación.
 */
export function reiniciar_selector_herramientas() {
    herramientas_disponibles = [];
    herramientas_seleccionadas = [];
    texto_busqueda = "";

    const buscador = document.getElementById("buscador-elementos");
    buscador.value = "";

    actualizar_vista_agregados();

    mostrar_mensaje(
        document.getElementById("lista-elementos-disponibles"),
        "Seleccioná una obra de origen."
    );
}
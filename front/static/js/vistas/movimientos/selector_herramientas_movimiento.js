import { obtener_herramientas } from "../../servicios/herramientas.js";
import {mostrar_mensaje,renderizar_herramientas_disponibles,renderizar_elementos_agregados} from "./vista_elementos_movimiento.js";

let herramientas_disponibles = [];
let herramientas_seleccionadas = [];
let texto_busqueda = "";
const REGISTROS_POR_PAGINA = 10;

let pagina_actual = 1;
let total_registros = 0;
let obra_actual = null;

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
 * Actualiza los controles de paginación.
 */
function actualizar_paginacion() {
    const boton_anterior = document.getElementById(
        "boton-pagina-anterior"
    );
    const boton_siguiente = document.getElementById(
        "boton-pagina-siguiente"
    );
    const texto_pagina = document.getElementById(
        "texto-pagina-herramientas"
    );
    const contenedor = document.getElementById(
        "paginacion-herramientas"
    );

    const total_paginas = Math.max(
        1,
        Math.ceil(total_registros / REGISTROS_POR_PAGINA)
    );

    contenedor.hidden = !obra_actual;

    boton_anterior.disabled = pagina_actual <= 1;
    boton_siguiente.disabled = pagina_actual >= total_paginas;

    texto_pagina.textContent =
        `Página ${pagina_actual} de ${total_paginas}`;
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
    herramientas_disponibles = [];
    herramientas_seleccionadas = [];
    pagina_actual = 1;
    total_registros = 0;
    obra_actual = id_obra || null;

    actualizar_vista_agregados();
    actualizar_paginacion();

    if (!obra_actual) {
        mostrar_mensaje(
            document.getElementById("lista-elementos-disponibles"),
            "Seleccioná una obra de origen."
        );
        return;
    }

    await cargar_pagina_herramientas();
}

/**
 * Configura los botones de paginación.
 */
export function configurar_paginacion_herramientas() {
    document.getElementById("boton-pagina-anterior")
        .addEventListener("click", async () => {
            if (pagina_actual <= 1) return;

            pagina_actual--;
            await cargar_pagina_herramientas();
        });

    document.getElementById("boton-pagina-siguiente")
        .addEventListener("click", async () => {
            const total_paginas = Math.ceil(
                total_registros / REGISTROS_POR_PAGINA
            );

            if (pagina_actual >= total_paginas) return;

            pagina_actual++;
            await cargar_pagina_herramientas();
        });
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
 * Carga una página de herramientas de la obra seleccionada.
 */
async function cargar_pagina_herramientas() {
    const contenedor = document.getElementById(
        "lista-elementos-disponibles"
    );

    mostrar_mensaje(contenedor, "Cargando herramientas...");

    try {
        const resultado = await obtener_herramientas({
            pagina: pagina_actual,
            obra: obra_actual
        });

        herramientas_disponibles = resultado.datos;
        total_registros = resultado.total_registros;

        actualizar_vista_disponibles();
        actualizar_paginacion();
    } catch (error) {
        console.error("Error al cargar herramientas:", error);

        mostrar_mensaje(
            contenedor,
            "No se pudieron cargar las herramientas."
        );
    }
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
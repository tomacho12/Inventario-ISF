import { sin_acentos } from "../../utilidades.js";
import { pedir_cantidad } from "./cantidad_qr.js";
import { obtener_herramientas } from "../../servicios/herramientas.js";
import { obtener_consumibles } from "../../servicios/consumibles.js";
import { obtener_id_tipo_calzado } from "../../servicios/tipos_consumibles.js";
import { mostrar_mensaje, renderizar_disponibles, renderizar_elementos_agregados } from "./vista_elementos_movimiento.js";

/*
 * Selector de lo que viaja en un movimiento.
 *
 * Tiene tres pestañas (herramientas, consumibles y botas) que muestran lo que
 * hay en la obra de origen. Las herramientas se agregan de a una; los
 * consumibles y las botas, con una cantidad (como máximo, el stock del origen).
 */

let pestana = "herramientas";
let disponibles = [];       // elementos de la página actual de la pestaña
let seleccionados = [];     // {tipo, id, nombre, detalle, cantidad, maximo}
let texto_busqueda = "";

let pagina_actual = 1;
let total_registros = 0;
let por_pagina = 10;
let obra_actual = null;
let id_tipo_calzado = null;

const MENSAJE_SIN_ORIGEN = "Seleccioná una obra de origen.";


/**
 * Elementos seleccionados, con el formato que espera la API.
 */
export function obtener_elementos_seleccionados() {
    return seleccionados.map(elemento =>
        elemento.tipo === "herramienta"
            ? { tipo: "herramienta", id: elemento.id }
            : { tipo: "consumible", id: elemento.id, cantidad: elemento.cantidad }
    );
}


function desde_herramienta(herramienta) {
    return {
        tipo: "herramienta",
        id: herramienta.id,
        nombre: [herramienta.tipos, herramienta.marca, herramienta.modelo].filter(Boolean).join(" "),
        detalle: `Serie: ${herramienta.serie ?? "Sin serie"}`,
    };
}


function desde_consumible(consumible) {
    const unidad = consumible.unidad_medida ? ` ${consumible.unidad_medida}` : "";
    const talle = consumible.talle ? ` · talle ${consumible.talle}` : "";

    return {
        tipo: "consumible",
        id: consumible.id,
        nombre: [consumible.nombre, consumible.marca, consumible.modelo].filter(Boolean).join(" "),
        detalle: `Hay ${consumible.cantidad}${unidad} en el origen${talle}`,
        cantidad: 1,
        maximo: consumible.cantidad,
    };
}


function esta_seleccionado(elemento) {
    return seleccionados.some(
        seleccionado => seleccionado.tipo === elemento.tipo && seleccionado.id === elemento.id
    );
}


function actualizar_vista_disponibles() {
    const busqueda = sin_acentos(texto_busqueda.trim());
    const visibles = disponibles.filter(elemento =>
        !esta_seleccionado(elemento)
        && sin_acentos(`${elemento.nombre} ${elemento.detalle}`).includes(busqueda)
    );

    renderizar_disponibles(
        document.getElementById("lista-elementos-disponibles"),
        visibles,
        agregar_elemento
    );
}


function actualizar_vista_agregados() {
    renderizar_elementos_agregados(
        document.getElementById("elementos-agregados"),
        document.getElementById("cantidad-elementos-agregados"),
        seleccionados,
        quitar_elemento
    );
}


function actualizar_paginacion() {
    const total_paginas = Math.max(1, Math.ceil(total_registros / por_pagina));

    document.getElementById("paginacion-herramientas").hidden = !obra_actual;
    document.getElementById("boton-pagina-anterior").disabled = pagina_actual <= 1;
    document.getElementById("boton-pagina-siguiente").disabled = pagina_actual >= total_paginas;
    document.getElementById("texto-pagina-herramientas").textContent =
        `Página ${pagina_actual} de ${total_paginas}`;
}


function agregar_elemento(elemento, cantidad = 1) {
    if (esta_seleccionado(elemento)) return;

    seleccionados.push({ ...elemento, cantidad });

    actualizar_vista_disponibles();
    actualizar_vista_agregados();
}


function quitar_elemento(elemento) {
    seleccionados = seleccionados.filter(
        seleccionado => !(seleccionado.tipo === elemento.tipo && seleccionado.id === elemento.id)
    );

    actualizar_vista_disponibles();
    actualizar_vista_agregados();
}


/**
 * Trae una página de la pestaña actual desde la obra de origen.
 */
async function pedir_pagina() {
    if (pestana === "herramientas") {
        const resultado = await obtener_herramientas({ pagina: pagina_actual, obra: obra_actual });
        return { ...resultado, datos: resultado.datos.map(desde_herramienta) };
    }

    const filtros = { pagina: pagina_actual, obra: obra_actual, con_stock: true };

    if (pestana === "botas") {
        id_tipo_calzado ??= await obtener_id_tipo_calzado();
        filtros.tipo = id_tipo_calzado;
    }

    const resultado = await obtener_consumibles(filtros);
    return { ...resultado, datos: resultado.datos.map(desde_consumible) };
}


async function cargar_pagina() {
    const contenedor = document.getElementById("lista-elementos-disponibles");

    if (!obra_actual) {
        mostrar_mensaje(contenedor, MENSAJE_SIN_ORIGEN);
        actualizar_paginacion();
        return;
    }

    mostrar_mensaje(contenedor, "Cargando...");

    try {
        const resultado = await pedir_pagina();

        disponibles = resultado.datos;
        total_registros = resultado.total_registros;
        por_pagina = resultado.registros_por_pagina ?? por_pagina;

        actualizar_vista_disponibles();
        actualizar_paginacion();
    } catch (error) {
        console.error("Error al cargar los elementos:", error);
        mostrar_mensaje(contenedor, "No se pudieron cargar los elementos.");
    }
}


/**
 * Cambia la obra de origen: vacía la selección y carga lo que hay en ella.
 */
export async function cargar_elementos_obra(id_obra) {
    disponibles = [];
    seleccionados = [];
    pagina_actual = 1;
    total_registros = 0;
    obra_actual = id_obra || null;

    actualizar_vista_agregados();
    await cargar_pagina();
}


/**
 * Configura las pestañas Herramientas / Consumibles / Botas.
 */
export function configurar_pestanas() {
    const pestanas = document.querySelectorAll(".pestana-elemento");

    pestanas.forEach(boton => {
        boton.addEventListener("click", async () => {
            if (boton.dataset.tipo === pestana) return;

            pestanas.forEach(otra => otra.classList.toggle("activa", otra === boton));
            pestana = boton.dataset.tipo;
            pagina_actual = 1;
            await cargar_pagina();
        });
    });
}


export function configurar_paginacion() {
    document.getElementById("boton-pagina-anterior").addEventListener("click", async () => {
        if (pagina_actual <= 1) return;
        pagina_actual--;
        await cargar_pagina();
    });

    document.getElementById("boton-pagina-siguiente").addEventListener("click", async () => {
        if (pagina_actual >= Math.ceil(total_registros / por_pagina)) return;
        pagina_actual++;
        await cargar_pagina();
    });
}


export function configurar_busqueda() {
    const buscador = document.getElementById("buscador-elementos");

    buscador.addEventListener("input", () => {
        texto_busqueda = buscador.value;
        actualizar_vista_disponibles();
    });
}


/**
 * Deja el selector vacío para un movimiento nuevo.
 */
export function reiniciar_selector() {
    disponibles = [];
    seleccionados = [];
    texto_busqueda = "";
    obra_actual = null;
    pagina_actual = 1;
    total_registros = 0;

    document.getElementById("buscador-elementos").value = "";

    actualizar_vista_agregados();
    actualizar_paginacion();
    mostrar_mensaje(document.getElementById("lista-elementos-disponibles"), MENSAJE_SIN_ORIGEN);
}


/** Ids de las herramientas marcadas como rotas. */
export function obtener_rotas() {
    const ids = estado => seleccionados
        .filter(e => e.tipo === "herramienta" && e.estado === estado)
        .map(e => e.id);
    return { rotas: ids("rota"), rotas_baja: ids("baja") };
}


/**
 * Agrega lo que devolvió la búsqueda por QR. Si no hay origen, lo toma del
 * primer elemento. Devuelve el mensaje para mostrar al usuario.
 */
export async function agregar_escaneado(resultado) {
    const select = document.getElementById("campo-origen");
    const es_herramienta = resultado.tipo === "herramienta";
    const filas = es_herramienta ? [resultado.herramienta] : resultado.stock;
    const nombre = filas[0].nombre;
    let origen = Number(select.value);

    if (!origen) {
        const obras = new Set(filas.map(f => f.obras_id));
        if (obras.size > 1) return `${nombre} está en varias obras: elegí primero el origen.`;
        origen = filas[0].obras_id;
        if (!origen) return `${nombre} está dado de baja.`;
        select.value = String(origen);
        await cargar_elementos_obra(String(origen));
    }

    const fila = filas.find(f => f.obras_id === origen);
    if (!fila) return `${nombre} no está en el origen (está en ${filas[0].obra ?? "ninguna obra"}).`;

    const elemento = es_herramienta
        ? desde_herramienta({ ...fila, tipos: fila.nombre })
        : desde_consumible(fila);
    if (esta_seleccionado(elemento)) return `${nombre} ya está en la lista.`;

    if (es_herramienta) {
        agregar_elemento(elemento);
        return `Agregado: ${nombre}`;
    }

    const cantidad = await pedir_cantidad(elemento.nombre, elemento.maximo);
    if (!cantidad) return `No se agregó ${nombre}.`;
    agregar_elemento(elemento, cantidad);
    return `Agregado: ${cantidad} de ${nombre}`;
}

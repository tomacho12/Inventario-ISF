import { precargar_datos, toca_de_nuevo } from "./cache.js";
import { CLAVES } from "./claves_cache.js";
import { obtener_herramientas } from "./herramientas.js";
import { obtener_movimientos, obtener_resumen_movimientos } from "./movimientos.js";
import { obtener_consumibles } from "./consumibles.js";
import { obtener_id_tipo_calzado, obtener_tipos_consumibles } from "./tipos_consumibles.js";
import { obtener_obras } from "./obras.js";
import { obtener_marca } from "./marca.js";
import { obtener_estados } from "./estados.js";
import { obtener_tipos_herramientas } from "./tipos_herramientas.js";

/*
 * Precarga: después de mostrar el dashboard, en segundo plano, se piden los
 * datos de la primera página (sin filtros) de cada pestaña y los catálogos, y
 * se guardan en la caché. Así la primera vez que se abre cada pestaña se ve al
 * instante, y después se actualiza sola con los datos actuales (mostrar_rapido).
 *
 * Los filtros iniciales y las claves tienen que coincidir con los de cada página
 * (FILTROS en cada *_vistas.js y CLAVES en claves_cache.js).
 */

const PAGINAS = ["/herramientas", "/movimientos", "/consumibles", "/botas"];
const CADA_MINUTOS = 2;   // no repetir si se volvió al dashboard hace poco


function prefetch(url) {
    const link = document.createElement("link");
    link.rel = "prefetch";
    link.href = url;
    document.head.append(link);
}


/** URLs versionadas de todos los JS (del import map) y CSS (de la lista de base.html). */
function archivos_de_la_app() {
    try {
        const modulos = JSON.parse(document.querySelector('script[type="importmap"]').textContent).imports;
        const estilos = JSON.parse(document.getElementById("estilos-versionados").textContent);
        return [...Object.values(modulos), ...estilos];
    } catch {
        return [];
    }
}


/**
 * Pide el HTML de las pestañas y todos los JS y CSS de la app, para que el
 * navegador los tenga listos. Los JS y CSS tienen la version en la URL, así que
 * quedan guardados hasta que cambien.
 */
function precargar_paginas() {
    PAGINAS.forEach(prefetch);
    archivos_de_la_app().forEach(prefetch);
}


async function precargar_datos_de_las_pestanas() {
    const inicial = { pagina: 1 };

    // Catálogos (quedan guardados unos minutos, ver una_vez en cache.js)
    const catalogos = [obtener_obras(), obtener_marca(), obtener_estados(),
                       obtener_tipos_herramientas(), obtener_tipos_consumibles()];

    await Promise.allSettled([
        ...catalogos,
        precargar_datos(CLAVES.herramientas(inicial), () => obtener_herramientas(inicial)),
        precargar_datos(CLAVES.movimientos(inicial),
            () => Promise.all([obtener_movimientos(inicial), obtener_resumen_movimientos()])),
        precargar_datos(CLAVES.consumibles(inicial), () => obtener_consumibles(inicial)),
        obtener_id_tipo_calzado().then(tipo => {
            const filtros_botas = { ...inicial, tipo };
            return precargar_datos(CLAVES.botas(filtros_botas), () => obtener_consumibles(filtros_botas));
        }),
    ]);
}


/**
 * Arranca la precarga cuando el navegador esté libre, para no competir con lo
 * que se está mostrando.
 */
export function precargar_pestanas() {
    if (!toca_de_nuevo("precarga", CADA_MINUTOS)) {
        return;
    }

    const arrancar = () => {
        precargar_paginas();
        precargar_datos_de_las_pestanas();
    };

    if ("requestIdleCallback" in window) {
        requestIdleCallback(arrancar, { timeout: 2000 });
    } else {
        setTimeout(arrancar, 500);
    }
}

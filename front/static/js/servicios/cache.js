/**
 * Caché del front. Dos mecanismos:
 *
 * 1. Catálogos (obras, marcas, tipos, estados, usuario logueado): casi nunca
 *    cambian, así que se guardan unos minutos y se reusan entre páginas.
 *    Ver `una_vez`.
 *
 * 2. Listados y dashboard ("stale-while-revalidate"): se muestran al instante
 *    con lo último conocido y, en paralelo, se piden los datos actuales; cuando
 *    llegan, la pantalla se actualiza sola. Ver `mostrar_rapido`. Las acciones
 *    (registrar un movimiento, un alta...) no se ven afectadas: el back siempre
 *    valida contra la base real.
 *
 * Todo se guarda en sessionStorage: es de esta pestaña y se borra al cerrarla.
 * Al iniciar sesión se borra todo (`limpiar_cache`), para que otro usuario no vea
 * datos del anterior.
 */

const PREFIJO = "isf:";
const MINUTOS_CATALOGOS = 5;

const en_memoria = new Map();


function leer(clave) {
    try {
        const texto = sessionStorage.getItem(PREFIJO + clave);
        return texto === null ? undefined : JSON.parse(texto);
    } catch {
        return undefined;
    }
}


function guardar(clave, valor) {
    try {
        sessionStorage.setItem(PREFIJO + clave, JSON.stringify(valor));
    } catch {
        // Sin lugar o sin sessionStorage: se sigue sin caché
    }
}


/**
 * Borra todo lo guardado. Se llama al iniciar sesión.
 */
export function limpiar_cache() {
    en_memoria.clear();
    try {
        Object.keys(sessionStorage)
            .filter(clave => clave.startsWith(PREFIJO))
            .forEach(clave => sessionStorage.removeItem(clave));
    } catch {
        // Sin sessionStorage: no hay nada que borrar
    }
}


/**
 * Catálogos: devuelve la respuesta de `pedir()` para esa clave, pidiéndola solo
 * si no hay una guardada de los últimos minutos. Dentro de la misma página,
 * varios pedidos simultáneos comparten el mismo viaje al back.
 * Si el pedido falla, no queda guardado y se vuelve a intentar la próxima vez.
 *
 * @param {string} clave - Identifica el pedido (ej. "obras").
 * @param {Function} pedir - Función async que hace el pedido.
 */
export function una_vez(clave, pedir) {
    if (en_memoria.has(clave)) {
        return en_memoria.get(clave);
    }

    const guardado = leer(`catalogo:${clave}`);
    if (guardado && Date.now() - guardado.cuando < MINUTOS_CATALOGOS * 60 * 1000) {
        const promesa = Promise.resolve(guardado.valor);
        en_memoria.set(clave, promesa);
        return promesa;
    }

    const promesa = pedir()
        .then(valor => {
            guardar(`catalogo:${clave}`, { cuando: Date.now(), valor });
            return valor;
        })
        .catch(error => {
            en_memoria.delete(clave);
            throw error;
        });
    en_memoria.set(clave, promesa);
    return promesa;
}


// Número del último pedido de cada vista, para descartar respuestas viejas
// (por ejemplo, si se cambia de filtro antes de que llegue la anterior).
const ultimo_pedido = new Map();

/**
 * Stale-while-revalidate: si hay datos guardados para esta clave los muestra
 * al instante, y después muestra los actuales cuando llegan.
 *
 * @param {string} vista - Qué parte de la pantalla se actualiza (ej. "tabla-botas").
 * @param {string} clave - Identifica los datos, incluidos filtros y página.
 * @param {Function} pedir - Función async que trae los datos actuales.
 * @param {Function} mostrar - Dibuja los datos (puede llamarse dos veces).
 */
export async function mostrar_rapido(vista, clave, pedir, mostrar) {
    const numero = (ultimo_pedido.get(vista) ?? 0) + 1;
    ultimo_pedido.set(vista, numero);

    const guardado = leer(`datos:${clave}`);
    if (guardado !== undefined) {
        mostrar(guardado);
    }

    const actual = await pedir();

    // Si mientras tanto se pidió otra cosa en esta vista, esta respuesta ya no sirve
    if (ultimo_pedido.get(vista) !== numero) {
        return;
    }

    guardar(`datos:${clave}`, actual);
    mostrar(actual);
}


/**
 * Pide los datos y los deja guardados para `mostrar_rapido`, sin mostrarlos.
 * Lo usa la precarga del dashboard. Si falla, no pasa nada: la página los
 * pedirá al abrirse, como siempre.
 *
 * @param {string} clave - La misma clave que usa la página (ver claves_cache.js).
 * @param {Function} pedir - Función async que trae los datos.
 */
export async function precargar_datos(clave, pedir) {
    try {
        guardar(`datos:${clave}`, await pedir());
    } catch {
        // Sin conexión o error del back: se ignora
    }
}


/**
 * True si pasaron al menos `minutos` desde la última vez que se marcó `nombre`,
 * y en ese caso lo marca de nuevo. Sirve para no repetir la precarga en cada
 * visita al dashboard.
 */
export function toca_de_nuevo(nombre, minutos) {
    const ultima = leer(`marca:${nombre}`);
    if (ultima && Date.now() - ultima < minutos * 60 * 1000) {
        return false;
    }
    guardar(`marca:${nombre}`, Date.now());
    return true;
}

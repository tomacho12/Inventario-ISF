
/**
 * Configura un <select> como filtro.
 *
 * Obtiene las opciones mediante un servicio, las carga en el <select>
 * y agrega un listener para detectar cambios en la selección.
 *
 * Al seleccionar una opción, actualiza el objeto `filtros` y ejecuta
 * la función `onCambio` para aplicar el nuevo filtro.
 *
 * @param {Object} opciones - Configuración del filtro.
 * @param {string} opciones.idSelect - ID del <select> en el DOM.
 * @param {Function} opciones.obtenerOpciones - Función que obtiene las opciones.
 * @param {string} opciones.claveFiltro - Propiedad de `filtros` que se actualizará.
 * @param {string} opciones.campoTexto - Propiedad utilizada como texto visible.
 * @param {Object} opciones.filtros - Objeto que contiene los filtros actuales.
 * @param {Function} opciones.onCambio - Función ejecutada al cambiar el filtro.
 *
 * @example
 * configurar_filtro_select({
 *     idSelect: "filtro-obra",
 *     obtenerOpciones: obtener_obras,
 *     claveFiltro: "obra",
 *     campoTexto: "nombre",
 *     filtros: FILTROS,
 *     onCambio: recargar_tabla
 * });
 */
export function configurar_filtro_select({
    idSelect,
    obtenerOpciones,
    claveFiltro,
    campoTexto,
    filtros,
    onCambio
}) {
    poblar_select(idSelect, obtenerOpciones, campoTexto).then(select => {
        select.addEventListener("change", () => {
            filtros[claveFiltro] = select.value;
            onCambio();
        });
    });
}


/**
 * Carga las opciones de un servicio dentro de un <select>.
 *
 * Esta función se encarga únicamente de poblar el <select>.
 * No agrega eventos ni modifica el objeto de filtros.
 *
 * @param {string} idSelect - ID del <select> en el DOM.
 * @param {Function} obtenerOpciones - Función que obtiene las opciones.
 * @param {string} campoTexto - Propiedad utilizada como texto visible.
 *
 * @returns {Promise<HTMLSelectElement>} <select> ya poblado.
 */
async function poblar_select(idSelect, obtenerOpciones, campoTexto) {
    const select = document.getElementById(idSelect);
    const opciones = await obtenerOpciones();

    opciones.forEach(op => {
        const option = document.createElement("option");

        option.value = op.id;
        option.textContent = op[campoTexto];

        select.appendChild(option);
    });

    return select;
}


/**
 * Configura un <select> para utilizarlo como selector simple.
 *
 * Carga las opciones del <select>, pero no agrega lógica de filtros
 * ni modifica ningún objeto externo.
 *
 * Se utiliza para selects pertenecientes a formularios o popups.
 *
 * @param {Object} opciones - Configuración del selector.
 * @param {string} opciones.idSelect - ID del <select> en el DOM.
 * @param {Function} opciones.obtenerOpciones - Función que obtiene las opciones.
 * @param {string} opciones.campoTexto - Propiedad utilizada como texto visible.
 *
 * @returns {Promise<HTMLSelectElement>} <select> ya poblado.
 */
export function configurar_select_simple({
    idSelect,
    obtenerOpciones,
    campoTexto
}) {
    return poblar_select(idSelect, obtenerOpciones, campoTexto);
}


/**
 * Configura un <datalist> con opciones obtenidas desde un servicio.
 *
 * Cada opción utiliza el valor indicado por `campoTexto` como texto
 * visible y almacena su ID en el atributo `data-id`.
 *
 * @param {Object} opciones - Configuración del datalist.
 * @param {string} opciones.idDatalist - ID del <datalist> en el DOM.
 * @param {Function} opciones.obtenerOpciones - Función que obtiene las opciones.
 * @param {string} opciones.campoTexto - Propiedad utilizada como valor visible.
 *
 * @returns {void}
 */
export function configurar_datalist({
    idDatalist,
    obtenerOpciones,
    campoTexto
}) {
    return poblar_datalist(idDatalist, obtenerOpciones, campoTexto);
}


/**
 * Carga las opciones de un servicio dentro de un <datalist>.
 *
 * Elimina las opciones existentes antes de cargar las nuevas para
 * evitar duplicados.
 *
 * @param {string} idDatalist - ID del <datalist> en el DOM.
 * @param {Function} obtenerOpciones - Función que obtiene las opciones.
 * @param {string} campoTexto - Propiedad utilizada como valor visible.
 *
 * @returns {Promise<void>}
 */
async function poblar_datalist(idDatalist, obtenerOpciones, campoTexto) {
    const datalist = document.getElementById(idDatalist);
    const opciones = await obtenerOpciones();

    datalist.innerHTML = "";

    opciones.forEach(op => {
        const option = document.createElement("option");

        option.value = op[campoTexto];
        option.dataset.id = op.id;

        datalist.appendChild(option);
    });
}

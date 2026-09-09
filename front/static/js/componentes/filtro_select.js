/**
 * Configura un <select> de filtro genérico: carga sus opciones desde un
 * servicio y actualiza un objeto de filtros cuando el usuario elige una.
 *
 * @param {Object} opciones
 * @param {string} opciones.idSelect - id del elemento <select> en el DOM.
 * @param {Function} opciones.obtenerOpciones - función async que retorna un arreglo de objetos.
 * @param {string} opciones.claveFiltro - clave a escribir en el objeto `filtros` (ej. "obra").
 * @param {string} [opciones.campoValor="id"] - campo del objeto a usar como value de la <option>.
 * @param {string} opciones.campoTexto - campo del objeto a usar como texto visible de la <option>.
 * @param {Object} opciones.filtros - objeto compartido de filtros (se muta directamente).
 * @param {Function} opciones.onCambio - callback a ejecutar cuando cambia la selección (ej. recargar tabla).
 *
 * @returns {Promise<HTMLSelectElement>} el elemento <select> configurado.
 *
 * Ejemplo de uso:
 *   configurar_filtro_select({
 *       idSelect: "filtro-obra",
 *       obtenerOpciones: obtener_obras,
 *       claveFiltro: "obra",
 *       campoTexto: "nombre",
 *       filtros: FILTROS,
 *       onCambio: recargar_tabla,
 *   });
 */
// función interna, solo puebla el select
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

// la de filtros la usa y le agrega el listener de filtrado
export function configurar_filtro_select({ idSelect, obtenerOpciones, claveFiltro, campoTexto, filtros, onCambio }) {
    poblar_select(idSelect, obtenerOpciones, campoTexto).then(select => {
        select.addEventListener("change", () => {
            filtros[claveFiltro] = select.value;
            onCambio();
        });
    });
}

// FILTROS DE POPUP
export function configurar_select_simple({ idSelect, obtenerOpciones, campoTexto }) {
    return poblar_select(idSelect, obtenerOpciones, campoTexto);
}


export function configurar_datalist({ idDatalist, obtenerOpciones, campoTexto }) {
    return poblar_datalist(idDatalist, obtenerOpciones, campoTexto);
}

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
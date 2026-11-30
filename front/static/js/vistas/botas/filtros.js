/**
 * Filtros de la página Botas.
 *
 * Por ahora se filtra en el navegador sobre todas las botas del nodo,
 * porque el listado no está paginado. Cuando se agregue la paginación
 * en el back, estos filtros deberían pasar a ser parámetros de la consulta.
 */

/**
 * Agrega opciones a un select sin repetir valores.
 *
 * @param {HTMLSelectElement} select
 * @param {Array<{valor: string, texto: string}>} opciones
 */
function agregar_opciones(select, opciones) {
    opciones.forEach(function ({ valor, texto }) {
        const opcion = document.createElement("option");
        opcion.value = valor;
        opcion.textContent = texto;
        select.append(opcion);
    });
}

/**
 * Llena los selects de obra y talle con los valores presentes en las botas.
 *
 * @param {Array<Object>} botas
 */
export function cargar_opciones_filtros(botas) {
    const obras = new Map();
    const talles = new Set();

    botas.forEach(function (bota) {
        if (bota.obras_id !== null) {
            obras.set(String(bota.obras_id), bota.obra);
        }
        if (bota.talle !== null) {
            talles.add(bota.talle);
        }
    });

    agregar_opciones(
        document.getElementById("obra"),
        [...obras].map(([valor, texto]) => ({ valor, texto }))
    );

    agregar_opciones(
        document.getElementById("filtro-talle"),
        [...talles]
            .sort((a, b) => a.localeCompare(b, "es", { numeric: true }))
            .map(talle => ({ valor: talle, texto: talle }))
    );
}

/**
 * Devuelve las botas que cumplen con los filtros elegidos en la página.
 *
 * @param {Array<Object>} botas
 * @returns {Array<Object>}
 */
export function aplicar_filtros(botas) {
    const texto = document.getElementById("buscar").value.trim().toLowerCase();
    const obra = document.getElementById("obra").value;
    const talle = document.getElementById("filtro-talle").value;

    return botas.filter(function (bota) {
        const coincide_texto = !texto
            || (bota.modelo || "").toLowerCase().includes(texto)
            || (bota.marca || "").toLowerCase().includes(texto);
        const coincide_obra = !obra || String(bota.obras_id) === obra;
        const coincide_talle = !talle || bota.talle === talle;

        return coincide_texto && coincide_obra && coincide_talle;
    });
}

/**
 * Conecta el botón Filtrar y la tecla Enter del buscador.
 *
 * @param {Function} al_filtrar - Se llama cada vez que cambian los filtros.
 */
export function configurar_filtros(al_filtrar) {
    document.getElementById("boton-filtrar").addEventListener("click", al_filtrar);

    document.getElementById("buscar").addEventListener("keydown", function (evento) {
        if (evento.key === "Enter") {
            al_filtrar();
        }
    });
}

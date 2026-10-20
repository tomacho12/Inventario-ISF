/**
 * Muestra un mensaje dentro de un contenedor.
 */
export function mostrar_mensaje(contenedor, mensaje) {
    const elemento = document.createElement("p");

    elemento.className = "mensaje-sin-elementos";
    elemento.textContent = mensaje;

    contenedor.replaceChildren(elemento);
}


/**
 * Renderiza las herramientas disponibles para agregar al movimiento.
 */
export function renderizar_herramientas_disponibles(
    contenedor,
    herramientas,
    seleccionadas,
    texto_busqueda,
    al_agregar
) {
    const busqueda = texto_busqueda.trim().toLowerCase();

    const filtradas = herramientas.filter(herramienta => {
        const ya_agregada = seleccionadas.some(
            seleccionada => seleccionada.id === herramienta.id
        );

        const texto = [
            herramienta.tipos,
            herramienta.marca,
            herramienta.modelo,
            herramienta.serie
        ].filter(Boolean).join(" ").toLowerCase();

        return !ya_agregada && texto.includes(busqueda);
    });

    contenedor.replaceChildren();

    if (filtradas.length === 0) {
        mostrar_mensaje(
            contenedor,
            "No hay herramientas que coincidan con la búsqueda."
        );
        return;
    }

    filtradas.forEach(herramienta => {
        const tarjeta = document.createElement("div");
        tarjeta.className = "elemento-disponible";

        const descripcion = document.createElement("div");
        descripcion.className = "informacion-elemento";

        const nombre = document.createElement("p");
        nombre.className = "nombre-elemento";
        nombre.textContent = [
            herramienta.tipos,
            herramienta.marca,
            herramienta.modelo
        ].filter(Boolean).join(" ");

        const serie = document.createElement("p");
        serie.className = "detalle-elemento";
        serie.textContent = `Serie: ${herramienta.serie ?? "Sin serie"}`;

        const estado = document.createElement("p");
        estado.className = "detalle-elemento";
        estado.textContent = `Estado: ${herramienta.estado ?? "Sin estado"}`;

        const boton = document.createElement("button");
        boton.type = "button";
        boton.className = "boton-agregar-elemento";
        boton.textContent = "Agregar";
        boton.addEventListener("click", () => al_agregar(herramienta));

        descripcion.append(nombre, serie, estado);
        tarjeta.append(descripcion, boton);
        contenedor.appendChild(tarjeta);
    });
}



/**
 * Renderiza los elementos seleccionados para la operación.
 */
export function renderizar_elementos_agregados(
    contenedor,
    contador,
    herramientas,
    al_quitar
) {
    contador.textContent = `${herramientas.length} elementos`;
    contenedor.replaceChildren();

    if (herramientas.length === 0) {
        mostrar_mensaje(
            contenedor,
            "Todavía no agregaste ningún elemento."
        );
        return;
    }

    herramientas.forEach(herramienta => {
        const tarjeta = document.createElement("div");
        tarjeta.className = "elemento-agregado";

        const descripcion = document.createElement("div");
        descripcion.className = "informacion-elemento";

        const nombre = document.createElement("p");
        nombre.className = "nombre-elemento";
        nombre.textContent = [
            herramienta.tipos,
            herramienta.marca,
            herramienta.modelo
        ].filter(Boolean).join(" ");

        const serie = document.createElement("p");
        serie.className = "detalle-elemento";
        serie.textContent = `Serie: ${herramienta.serie ?? "Sin serie"}`;

        const estado = document.createElement("p");
        estado.className = "detalle-elemento";
        estado.textContent = `Estado: ${herramienta.estado ?? "Sin estado"}`;

        const boton = document.createElement("button");
        boton.type = "button";
        boton.className = "boton-agregar-elemento";
        boton.textContent = "Quitar";
        boton.addEventListener("click", () => al_quitar(herramienta.id));

        descripcion.append(nombre, serie, estado);
        tarjeta.append(descripcion, boton);
        contenedor.appendChild(tarjeta);
    });
}

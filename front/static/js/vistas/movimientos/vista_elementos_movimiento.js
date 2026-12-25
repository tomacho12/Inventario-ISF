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
 * Campo para elegir la cantidad de un consumible (entre 1 y su stock).
 */
function crear_campo_cantidad(elemento, al_cambiar) {
    const campo = document.createElement("input");
    campo.type = "number";
    campo.className = "cantidad-elemento";
    campo.min = 1;
    campo.max = elemento.maximo;
    campo.value = elemento.cantidad;
    campo.setAttribute("aria-label", `Cantidad de ${elemento.nombre}`);

    campo.addEventListener("change", () => {
        const cantidad = Math.min(Math.max(1, Math.trunc(Number(campo.value)) || 1), elemento.maximo);
        campo.value = cantidad;
        al_cambiar(cantidad);
    });

    return campo;
}


/**
 * Arma la fila de un elemento: descripción, cantidad (si es consumible) y un botón.
 */
function crear_fila(clase, elemento, texto_boton, al_tocar, campo_cantidad = null) {
    const fila = document.createElement("div");
    fila.className = clase;

    const descripcion = document.createElement("div");
    descripcion.className = "informacion-elemento";

    const nombre = document.createElement("p");
    nombre.className = "nombre-elemento";
    nombre.textContent = `${elemento.tipo === "herramienta" ? "🔧" : "📦"} ${elemento.nombre}`;

    const detalle = document.createElement("p");
    detalle.className = "detalle-elemento";
    detalle.textContent = elemento.detalle;

    descripcion.append(nombre, detalle);

    const acciones = document.createElement("div");
    acciones.className = "acciones-elemento";

    if (campo_cantidad) {
        acciones.append(campo_cantidad);
    }

    const boton = document.createElement("button");
    boton.type = "button";
    boton.className = "boton-agregar-elemento";
    boton.textContent = texto_boton;
    boton.addEventListener("click", al_tocar);
    acciones.append(boton);

    fila.append(descripcion, acciones);
    return fila;
}


/**
 * Renderiza lo disponible en el origen para agregar al movimiento.
 */
export function renderizar_disponibles(contenedor, elementos, al_agregar) {
    contenedor.replaceChildren();

    if (elementos.length === 0) {
        mostrar_mensaje(contenedor, "No hay elementos disponibles que coincidan con la búsqueda.");
        return;
    }

    elementos.forEach(elemento => {
        let cantidad = 1;
        const campo = elemento.tipo === "consumible"
            ? crear_campo_cantidad(elemento, nueva => { cantidad = nueva; })
            : null;

        contenedor.appendChild(
            crear_fila("elemento-disponible", elemento, "Agregar", () => al_agregar(elemento, cantidad), campo)
        );
    });
}


/**
 * Renderiza lo que ya se agregó al movimiento; en los consumibles se puede
 * cambiar la cantidad.
 */
export function renderizar_elementos_agregados(contenedor, contador, elementos, al_quitar) {
    contador.textContent = `${elementos.length} elementos`;
    contenedor.replaceChildren();

    if (elementos.length === 0) {
        mostrar_mensaje(contenedor, "Todavía no agregaste ningún elemento.");
        return;
    }

    elementos.forEach(elemento => {
        const campo = elemento.tipo === "consumible"
            ? crear_campo_cantidad(elemento, nueva => { elemento.cantidad = nueva; })
            : crear_selector_estado(elemento);

        contenedor.appendChild(
            crear_fila("elemento-agregado", elemento, "Quitar", () => al_quitar(elemento), campo)
        );
    });
}


/** Solo se cambia si la herramienta está rota. */
function crear_selector_estado(elemento) {
    const select = document.createElement("select");
    select.className = "estado-elemento";
    for (const [valor, texto] of [["", "En condiciones"], ["rota", "Rota: enviar"], ["baja", "Rota: dar de baja"]]) {
        select.add(new Option(texto, valor));
    }
    select.value = elemento.estado ?? "";
    select.addEventListener("change", () => { elemento.estado = select.value; });
    return select;
}

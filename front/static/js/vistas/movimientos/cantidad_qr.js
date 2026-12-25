/**
 * Pregunta cuánto se va a mover de un consumible escaneado.
 * Devuelve la cantidad, o null si se cancela.
 */
export function pedir_cantidad(nombre, maximo) {
    const cuadro = document.createElement("dialog");
    const titulo = document.createElement("h3");
    const detalle = document.createElement("p");
    const campo = document.createElement("input");
    const agregar = document.createElement("button");
    const cancelar = document.createElement("button");

    const contenedor = document.createElement("div");
    const acciones = document.createElement("div");
    cuadro.className = "popup-cantidad";
    contenedor.className = "campo-formulario";
    acciones.className = "acciones-qr";

    titulo.textContent = nombre;
    detalle.textContent = `¿Cuánto vas a mover? Hay ${maximo} en el origen.`;
    Object.assign(campo, { type: "number", inputMode: "numeric", min: 1, max: maximo, step: 1, required: true });
    Object.assign(agregar, { type: "button", textContent: "Agregar", className: "boton-registrar" });
    Object.assign(cancelar, { type: "button", textContent: "Cancelar", className: "boton-cancelar" });

    contenedor.append(campo);
    acciones.append(cancelar, agregar);
    cuadro.append(titulo, detalle, contenedor, acciones);
    document.getElementById("popup-crear-movimiento").append(cuadro);

    return new Promise(resolver => {
        const confirmar = () => {
            if (campo.reportValidity()) cuadro.close(campo.value);
        };
        agregar.addEventListener("click", confirmar);
        cancelar.addEventListener("click", () => cuadro.close());
        campo.addEventListener("keydown", evento => {
            if (evento.key !== "Enter") return;
            evento.preventDefault();
            confirmar();
        });
        cuadro.addEventListener("close", () => {
            cuadro.remove();
            resolver(Number(cuadro.returnValue) || null);
        });
        cuadro.showModal();
        campo.focus();
    });
}

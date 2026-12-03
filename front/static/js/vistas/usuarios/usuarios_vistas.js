import {
    obtener_usuarios,
    obtener_opciones_usuarios,
    obtener_usuario_logueado,
    crear_usuario,
    actualizar_usuario,
} from "../../servicios/usuario.js";

/*
 * Página Usuarios (solo administradores): listar, crear, editar, cambiar rol
 * y desactivar. Los usuarios no se borran: se desactivan, porque quedan en el
 * historial de movimientos.
 */

let usuario_en_edicion = null;   // null = alta; si no, el usuario que se edita


function celda(texto) {
    const td = document.createElement("td");
    td.textContent = texto ?? "";
    return td;
}


function pintar_tabla(usuarios, id_logueado) {
    const tbody = document.querySelector("#tabla-usuarios tbody");
    tbody.replaceChildren();

    usuarios.forEach(usuario => {
        const fila = document.createElement("tr");
        const nombre = `${usuario.nombre} ${usuario.apellido}` + (usuario.id === id_logueado ? " (vos)" : "");

        const estado = document.createElement("td");
        const etiqueta = document.createElement("span");
        etiqueta.className = "etiqueta";
        etiqueta.textContent = usuario.activo ? "Activo" : "Desactivado";
        estado.append(etiqueta);

        const acciones = document.createElement("td");
        const editar = document.createElement("button");
        editar.type = "button";
        editar.className = "boton-cancelar";
        editar.textContent = "Editar";
        editar.addEventListener("click", () => abrir_popup(usuario));
        acciones.append(editar);

        const telefono = celda(usuario.telefono);
        telefono.style.whiteSpace = "nowrap";

        fila.append(
            celda(nombre), celda(usuario.email), telefono,
            celda(usuario.nodo), celda(usuario.rol === "ADMINISTRADOR" ? "Administrador" : "Estándar"),
            estado, acciones
        );
        if (!usuario.activo) {
            fila.style.opacity = "0.55";
        }
        tbody.append(fila);
    });

    document.getElementById("cantidad-registros").textContent =
        usuarios.length === 1 ? "1 usuario" : `${usuarios.length} usuarios`;
}


async function cargar_usuarios() {
    const [{ status, resultado }, logueado] = await Promise.all([obtener_usuarios(), obtener_usuario_logueado()]);

    if (status === 403) {
        document.getElementById("sin-permiso").hidden = false;
        document.getElementById("contenedor-usuarios").hidden = true;
        document.getElementById("boton-nuevo-usuario").hidden = true;
        return;
    }

    pintar_tabla(resultado, logueado?.id);
}


function llenar_select(id, opciones, texto) {
    const select = document.getElementById(id);
    opciones.forEach(opcion => {
        const elemento = document.createElement("option");
        elemento.value = opcion.id;
        elemento.textContent = texto(opcion);
        select.append(elemento);
    });
}


async function cargar_opciones() {
    const { status, resultado } = await obtener_opciones_usuarios();
    if (status !== 200) return;

    llenar_select("nodo_id", resultado.nodos, nodo => nodo.nombre);
    llenar_select("rol_id", resultado.roles, rol => (rol.rol === "ADMINISTRADOR" ? "Administrador" : "Estándar"));
}


function mostrar_error(texto) {
    const mensaje = document.getElementById("mensaje-error-usuario");
    mensaje.textContent = texto;
    mensaje.hidden = !texto;
}


function abrir_popup(usuario = null) {
    usuario_en_edicion = usuario;
    const formulario = document.getElementById("formulario-usuario");
    const password = document.getElementById("password");

    formulario.reset();
    mostrar_error("");

    if (usuario) {
        document.getElementById("titulo-popup-usuario").textContent = `Editar a ${usuario.nombre} ${usuario.apellido}`;
        document.getElementById("subtitulo-popup-usuario").textContent = "Cambiar datos, rol, nodo o estado";
        document.getElementById("etiqueta-password").textContent = "Nueva contraseña (vacía = no cambia)";
        password.required = false;

        for (const campo of ["nombre", "apellido", "email", "telefono", "nodo_id", "rol_id"]) {
            document.getElementById(campo).value = usuario[campo] ?? "";
        }
        document.getElementById("activo").value = usuario.activo ? "true" : "false";
    } else {
        document.getElementById("titulo-popup-usuario").textContent = "Nuevo usuario";
        document.getElementById("subtitulo-popup-usuario").textContent = "Dar acceso a una persona";
        document.getElementById("etiqueta-password").textContent = "Contraseña";
        password.required = true;
    }

    document.getElementById("popup-usuario").classList.remove("oculto");
}


function cerrar_popup() {
    document.getElementById("popup-usuario").classList.add("oculto");
    usuario_en_edicion = null;
}


function datos_del_formulario() {
    const campos = new FormData(document.getElementById("formulario-usuario"));
    const texto = nombre => (campos.get(nombre) || "").trim();

    const datos = {
        nombre: texto("nombre"),
        apellido: texto("apellido"),
        email: texto("email"),
        telefono: texto("telefono") || null,
        nodo_id: Number(campos.get("nodo_id")),
        rol_id: Number(campos.get("rol_id")),
        activo: campos.get("activo") === "true",
    };

    // En la edición, la contraseña vacía significa "no cambiarla"
    if (texto("password")) {
        datos.password = texto("password");
    }
    return datos;
}


async function guardar(evento) {
    evento.preventDefault();
    mostrar_error("");

    const boton = document.querySelector("#formulario-usuario .boton-guardar");
    boton.disabled = true;

    try {
        const datos = datos_del_formulario();
        const { status, resultado } = usuario_en_edicion
            ? await actualizar_usuario(usuario_en_edicion.id, datos)
            : await crear_usuario(datos);

        if (status !== 200 && status !== 201) {
            mostrar_error(resultado?.error || "No se pudo guardar el usuario.");
            return;
        }

        cerrar_popup();
        await cargar_usuarios();
    } catch (error) {
        console.error("Error al guardar el usuario:", error);
        mostrar_error("No se pudo conectar con el servidor.");
    } finally {
        boton.disabled = false;
    }
}


function main() {
    document.getElementById("boton-nuevo-usuario").addEventListener("click", () => abrir_popup());
    document.getElementById("cerrar-popup").addEventListener("click", cerrar_popup);
    document.getElementById("boton-cancelar").addEventListener("click", cerrar_popup);
    document.getElementById("formulario-usuario").addEventListener("submit", guardar);

    cargar_opciones();
    cargar_usuarios();
}

main();

import { formatear_fecha, separar_anio_mes_numero } from "../../utilidades.js";
import { obtener_herramientas_de_operaciones } from "../../servicios/movimientos.js";
import { MESES } from "../../configuracion.js";


export async function crear_minitabla(datos) {

    const tabla = document.createElement("table");
    tabla.classList.add("minitabla");

    const thead = tabla.createTHead();
    const fila_cabecera = document.createElement("tr");
    const columnas = ["id", "modelo", "marca", "serie", "herramienta"];

    columnas.forEach(function(columna) {
        const th = document.createElement("th");
        th.textContent = columna;
        fila_cabecera.appendChild(th);
    });

    thead.appendChild(fila_cabecera);
    const tbody = tabla.createTBody();

    datos.forEach(function(dato) {

        const fila = document.createElement("tr");
        columnas.forEach(function(columna) {
            const td = document.createElement("td");
            td.textContent = dato[columna];
            fila.appendChild(td);
        });

        tbody.appendChild(fila);
    });
    return tabla;
}

function crear_fecha(fecha) {

    const div_fecha = document.createElement("div");
    div_fecha.className = "fecha-movimiento";

    const fecha_formateada = formatear_fecha(fecha);
    const [dia, mes, anio] = separar_anio_mes_numero(fecha_formateada);

    const dia_strong = document.createElement("strong");
    dia_strong.textContent = dia;

    const mes_span = document.createElement("span");
    mes_span.textContent = MESES[mes - 1];

    const anio_small = document.createElement("small");
    anio_small.textContent = anio;

    div_fecha.append(
        dia_strong,
        mes_span,
        anio_small
    );

    return div_fecha;
}

function crear_encabezado(operacion) {

    const div_encabezado = document.createElement("div");
    div_encabezado.className = "encabezado-movimiento";

    const div_info = document.createElement("div");

    const h2_operacion = document.createElement("h2");
    h2_operacion.textContent =
        `Operación # ${operacion["operacion"]}`;

    const span_cantidad = document.createElement("span");
    span_cantidad.className = "identificador-herramienta";
    span_cantidad.textContent =
        `Se trasladaron ${operacion["cantidad_herramientas"]} herramientas`;

    div_info.append(
        h2_operacion,
        span_cantidad
    );

    const span_motivo = document.createElement("span");
    span_motivo.className = "etiqueta-movimiento";
    span_motivo.textContent = operacion["motivo"];

    div_encabezado.append(
        div_info,
        span_motivo
    );

    return div_encabezado;
}

function crear_ubicacion(ubicacion, clase_punto, etiqueta) {

    const div_ubicacion = document.createElement("div");
    div_ubicacion.className = "ubicacion-movimiento";

    const span_punto = document.createElement("span");
    span_punto.className = `punto-ubicacion ${clase_punto}`;

    const div_info = document.createElement("div");

    const small = document.createElement("small");
    small.textContent = etiqueta;

    const strong = document.createElement("strong");
    strong.textContent = ubicacion;

    div_info.append(
        small,
        strong
    );

    div_ubicacion.append(
        span_punto,
        div_info
    );

    return div_ubicacion;
}

function crear_recorrido(operacion) {

    const div_recorrido = document.createElement("div");
    div_recorrido.className = "recorrido-movimiento";

    const origen = crear_ubicacion(
        operacion["ubicacion_origen"],
        "punto-origen",
        "ORIGEN"
    );

    const destino = crear_ubicacion(
        operacion["ubicacion_destino"],
        "punto-destino",
        "DESTINO"
    );

    const span_flecha = document.createElement("span");
    span_flecha.className = "flecha-movimiento";
    span_flecha.textContent = "→";

    div_recorrido.append(
        origen,
        span_flecha,
        destino
    );

    return div_recorrido;
}

function crear_contenedor_herramientas() {

    const div_herramientas = document.createElement("div");
    div_herramientas.className = "herramientas-operacion";
    div_herramientas.style.display = "none";

    return div_herramientas;
}

async function cargar_herramientas(div_herramientas, operacion) {

    const herramientas = await obtener_herramientas_de_operaciones(
        operacion["operacion"]
    );

    const minitabla = await crear_minitabla(herramientas);

    div_herramientas.appendChild(minitabla);
}

function alternar_herramientas(div_herramientas, enlace) {

    if (div_herramientas.style.display === "none") {

        div_herramientas.style.display = "block";
        enlace.textContent = "Ocultar";

    } else {

        div_herramientas.style.display = "none";
        enlace.textContent = "Ver más";
    }
}

function crear_detalles(operacion) {

    const div_detalle = document.createElement("div");
    div_detalle.className = "detalles-movimiento";

    const span_nombre = document.createElement("span");
    span_nombre.textContent =
        `Usuario creador ${operacion["nombre"]}`;

    const enlace = document.createElement("a");
    enlace.href = "#";
    enlace.textContent = "Ver más";

    const div_herramientas = crear_contenedor_herramientas();

    let cargada = false;

    enlace.addEventListener("click", async function(evento) {

        evento.preventDefault();

        if (!cargada) {

            await cargar_herramientas(
                div_herramientas,
                operacion
            );

            cargada = true;
        }

        alternar_herramientas(
            div_herramientas,
            enlace
        );
    });

    div_detalle.append(
        span_nombre,
        enlace,
        div_herramientas
    );

    return div_detalle;
}

function crear_comentario(comentario) {

    const p = document.createElement("p");
    p.className = "comentario-movimiento";
    p.textContent = comentario;

    return p;
}

export function crear_tarjeta(operacion) {

    const lista_movimientos =
        document.getElementById("lista-movimientos");

    const tarjeta = document.createElement("article");
    tarjeta.className = "tarjeta-movimiento";

    const div_fecha = crear_fecha(
        operacion["fecha"]
    );

    const div_contenido = document.createElement("div");
    div_contenido.className = "contenido-movimiento";

    div_contenido.append(
        crear_encabezado(operacion),
        crear_recorrido(operacion),
        crear_detalles(operacion),
        crear_comentario(operacion["comentario"])
    );

    tarjeta.append(
        div_fecha,
        div_contenido
    );

    lista_movimientos.append(tarjeta);
}
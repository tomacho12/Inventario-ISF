// En el puerto 5002 (desarrollo en la PC) la API se llama directo.
// Si se entra por Caddy (celular o dominio), está en /api de la misma dirección.
export const URL_API = location.port === "5002" ? "http://127.0.0.1:5001" : "/api";

// Si la sesión vence con la página abierta, cualquier 401 de la API vuelve al login
if (location.pathname !== "/") {
    const pedir = window.fetch.bind(window);
    window.fetch = async (...argumentos) => {
        const respuesta = await pedir(...argumentos);
        if (respuesta.status === 401) location.replace("/");
        return respuesta;
    };
}

// herramientas_vistas
// El id de la base no se muestra: a una herramienta la identifica su serie
export const COLUMNAS_HERRAMIENTAS = ["Herramienta", "Marca", "Modelo", "Serie", "Estado", "Obra", "Comentarios"]
export const CLAVES_HERRAMIENTAS = ["tipos","marca", "modelo", "serie", "estado", "ubicacion", "comentarios"]

// botas_vistas
// consumibles_vistas
export const COLUMNAS_CONSUMIBLES = ["Consumible", "Tipo", "Marca", "Modelo", "Talle", "Cantidad", "Obra"]
export const CLAVES_CONSUMIBLES = ["nombre", "tipo", "marca", "modelo", "talle", "cantidad_con_unidad", "obra"]

export const COLUMNAS_BOTAS = ["Modelo", "Marca", "Talle", "Cantidad", "Obra"]
export const CLAVES_BOTAS = ["modelo", "marca", "talle", "cantidad", "obra"]

// DashBoard
export const TARJETAS = {
    'Total Herramientas': {
        descripcion: "herramientas registradas",
        emoji: "🛠️",
        config: "icono-tarjeta icono-azul"
    },
    'Disponibles': {
        descripcion: "Listas para usar",
        emoji: "✅",
        config:"icono-tarjeta icono-verde"
    },
    'En Obras': {
        descripcion: "Herramientas registradas",
        emoji: "🏗️",
        config: "icono-tarjeta icono-amarillo"
    },
    'Para Reparar': {
        descripcion: "Requieren atención",
        emoji: "🔧",
        config: "icono-tarjeta icono-rojo"
    },
};

export const MESES = ["ENE", "FEB", "MAR", "ABR", "MAY", "JUN", "JUL", "AGO", "SEP", "OCT", "NOV", "DIC"];

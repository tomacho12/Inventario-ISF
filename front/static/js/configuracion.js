export const URL_API = "http://127.0.0.1:5001";

// herramientas_vistas
export const COLUMNAS_HERRAMIENTAS = ["ID", "Herramienta", "Marca", "Modelo", "Serie", "Estado", "Obra", "Comentarios"]
export const CLAVES_HERRAMIENTAS = ["id","tipos","marca", "modelo", "serie", "estado", "ubicacion", "comentarios"]

// botas_vistas
export const COLUMNAS_BOTAS = ["ID", "Modelo", "Marca", "Talle", "Cantidad", "Obra"]
export const CLAVES_BOTAS = ["id", "modelo", "marca", "talle", "cantidad", "obra"]

// Paginacion
export const REGISTRO_POR_PAGINA = 10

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

export const CLAVES_HERRAMIENTAS_MOVIMIENTOS = ["id","tipos", "serie", "comentarios"]
import { configurar_filtros_herramientas } from "../../vistas/herramientas/filtros.js";
import { cargar_tabla_herramientas } from "../../vistas/herramientas/tabla.js";
import { configurar_popup_crear_herramienta } from "../../vistas/herramientas/popup.js";
import { configurar_boton_limpiar_filtros } from "../../componentes/boton_limpiar_filtros.js";

const FILTROS = { pagina: 1 };

const CLAVES_FILTROS = [
    "obra",
    "estado",
    "tipoherramienta",
    "serie"
];

function recargar_tabla() {
    cargar_tabla_herramientas(FILTROS);
}

function main() {
    document.addEventListener("DOMContentLoaded", function () {
        configurar_boton_limpiar_filtros("boton-limpiar-filtros", FILTROS,CLAVES_FILTROS, recargar_tabla);
    });

    configurar_filtros_herramientas(FILTROS, recargar_tabla);
    recargar_tabla();
    configurar_popup_crear_herramienta(() => {
        FILTROS.pagina = 1;
        recargar_tabla();
    });
}

main();
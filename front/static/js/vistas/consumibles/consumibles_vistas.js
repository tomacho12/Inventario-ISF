import { cargar_tabla_consumibles } from "./tabla.js";
import { configurar_filtros_consumibles } from "./filtros.js";
import { configurar_popup_consumibles } from "./popup.js";

const FILTROS = { pagina: 1 };

function recargar_tabla() {
    cargar_tabla_consumibles(FILTROS);
}

function main() {
    configurar_popup_consumibles(() => {
        FILTROS.pagina = 1;
        recargar_tabla();
    });
    configurar_filtros_consumibles(FILTROS, recargar_tabla);
    recargar_tabla();
}

main();

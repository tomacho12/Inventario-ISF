import { obtener_id_tipo_calzado } from "../../servicios/tipos_consumibles.js";
import { cargar_tabla_botas } from "./tabla.js";
import { configurar_filtros_botas } from "./filtros.js";
import { configurar_popup_botas } from "./popup.js";

const FILTROS = { pagina: 1 };

function recargar_tabla() {
    cargar_tabla_botas(FILTROS);
}

async function main() {
    const id_tipo_calzado = await obtener_id_tipo_calzado();
    if (id_tipo_calzado === null) {
        console.error("No existe el tipo de consumible de calzado de seguridad.");
        return;
    }
    FILTROS.tipo = id_tipo_calzado;

    configurar_popup_botas(id_tipo_calzado, () => {
        FILTROS.pagina = 1;
        recargar_tabla();
    });
    configurar_filtros_botas(FILTROS, recargar_tabla);
    recargar_tabla();
}

main();

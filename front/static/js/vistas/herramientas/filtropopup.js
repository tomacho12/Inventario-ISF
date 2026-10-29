import {configurar_select_simple,configurar_datalist} from "../../componentes/filtro_select.js";
import { obtener_obras } from "../../servicios/obras.js";
import { obtener_estados } from "../../servicios/estados.js";
import { obtener_tipos_herramientas } from "../../servicios/tipos_herramientas.js";
import { obtener_marca } from "../../servicios/marca.js";

export function configurar_popup_filtro_herramientas() {
    return Promise.all([
        configurar_select_simple({
            idSelect: "herramienta_popup",
            obtenerOpciones: obtener_tipos_herramientas,
            campoTexto: "tipos"
        }),

        configurar_select_simple({
            idSelect: "obra_destino",
            obtenerOpciones: obtener_obras,
            campoTexto: "nombre"
        }),

        configurar_select_simple({
            idSelect: "estados_id",
            obtenerOpciones: obtener_estados,
            campoTexto: "estado"
        }),

        configurar_datalist({
            idDatalist: "marca_id",
            obtenerOpciones: obtener_marca,
            campoTexto: "nombre"
        })
    ]);
}

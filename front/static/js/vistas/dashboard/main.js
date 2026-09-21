import { obtener_resumenes, obtener_previsualizacion_obras, obtener_ultimos_movimientos } from "../../servicios/dashboard.js";
import { crear_tarjetas } from "./contenedor_resumen.js";
import { generar_grafico } from "./grafico_herramientas.js";
import { prev_obras } from "./grafico_barra_obras.js";
import { agregar_datos, crear_cabecera, formatear_fecha } from "../../utilidades.js";


const COLUMNAS = ["herramientas","fecha", "ubicacion_origen","ubicacion_destino", "usuario"]

export async function gestor() {

    const contenedor_resumen = document.getElementById("contenedor-resumen")
    const datos_resumen =  await obtener_resumenes();
    const datos_sin_total_herramientas = { ...datos_resumen }
    delete datos_sin_total_herramientas["Total Herramientas"]
    crear_tarjetas(contenedor_resumen, datos_resumen)

    generar_grafico(Object.keys(datos_sin_total_herramientas ), Object.values(datos_sin_total_herramientas ))

    const s = await obtener_previsualizacion_obras()

    const nombres = [];
    const cantidades = [];

    for (let i = 0; i < s.length; i++) {
        nombres.push(s[i].Obra);
        cantidades.push(s[i].total);
    }

    prev_obras(nombres, cantidades)

    const ultimo_movimientos = await obtener_ultimos_movimientos()
    const tabla = document.getElementById("tabla-dashboard")
    crear_cabecera(tabla,COLUMNAS)

    for (const dato of ultimo_movimientos){
        console.log(ultimo_movimientos["fecha"])
        dato["fecha"] =  formatear_fecha(dato["fecha"])
    }
    agregar_datos(tabla,ultimo_movimientos,COLUMNAS)


}

gestor()
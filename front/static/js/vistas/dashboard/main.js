import { obtener_resumenes, obtener_previsualizacion_obras, obtener_ultimos_movimientos } from "../../servicios/dashboard.js";
import { crear_tarjetas } from "./contenedor_resumen.js";
import { generar_grafico } from "./grafico_herramientas.js";
import { prev_obras } from "./grafico_barra_obras.js";
import { agregar_datos, crear_cabecera, formatear_fecha } from "../../utilidades.js";
import { mostrar_rapido } from "../../servicios/cache.js";
import { precargar_pestanas } from "../../servicios/precarga.js";


const COLUMNAS = ["herramientas","fecha", "ubicacion_origen","ubicacion_destino", "usuario"]

export async function gestor() {
    // Muestra al instante lo último conocido y después lo actual.
    // Los tres pedidos salen juntos, en vez de esperar uno a otro.
    await mostrar_rapido(
        "dashboard",
        "dashboard",
        () => Promise.all([obtener_resumenes(), obtener_previsualizacion_obras(), obtener_ultimos_movimientos()]),
        ([datos_resumen, s, ultimo_movimientos]) => pintar_dashboard(datos_resumen, s, ultimo_movimientos)
    );
    // Con el dashboard ya dibujado, se dejan listas las demás pestañas
    precargar_pestanas();
}

function pintar_dashboard(datos_resumen, s, ultimo_movimientos) {
    // Se puede dibujar dos veces (lo guardado y lo actual): primero se vacía todo
    for (const id of ["contenedor-resumen", "grafico-estados", "barra-progreso", "tabla-dashboard"]) {
        document.getElementById(id).innerHTML = "";
    }

    const contenedor_resumen = document.getElementById("contenedor-resumen")
    const datos_sin_total_herramientas = { ...datos_resumen }
    delete datos_sin_total_herramientas["Total Herramientas"]
    crear_tarjetas(contenedor_resumen, datos_resumen)

    generar_grafico(Object.keys(datos_sin_total_herramientas ), Object.values(datos_sin_total_herramientas ))

    const nombres = [];
    const cantidades = [];

    for (let i = 0; i < s.length; i++) {
        nombres.push(s[i].Obra);
        cantidades.push(s[i].total);
    }

    prev_obras(nombres, cantidades)

    const tabla = document.getElementById("tabla-dashboard")
    crear_cabecera(tabla,COLUMNAS)

    for (const dato of ultimo_movimientos){
        dato["fecha"] =  formatear_fecha(dato["fecha"])
    }
    agregar_datos(tabla,ultimo_movimientos,COLUMNAS)


}

gestor()
import { obtener_resumenes } from "../../servicios/dashboard.js";
import {  TARJETAS } from "../../configuracion.js";

export  async function crear_tarjetas(contenedor_resumen,datos_resumen) {

    for (const elemento in datos_resumen){
        // Articulo
        const articulo = document.createElement("article");
        articulo.className = "tarjeta-resumen";
        
        // Encabezado
        const div_encabezado = document.createElement("div");
        div_encabezado.className = "encabezado-tarjeta";

        const span = document.createElement("span");
        span.innerText = elemento;

        const div_icono = document.createElement("div") 
        div_icono.className = TARJETAS[elemento].config
        div_icono.innerText = TARJETAS[elemento].emoji

        div_encabezado.appendChild(div_icono)

        div_encabezado.appendChild(span);
        articulo.appendChild(div_encabezado);

        // Valor
        const div_valor = document.createElement("div");
        div_valor.className = "valor-tarjeta";

        const strong =  document.createElement("strong");
        strong.innerText = datos_resumen[elemento];

        div_valor.appendChild(strong);
        articulo.appendChild(div_valor);

        // Descripcion
        const span_descripcion =  document.createElement("span")
        span_descripcion.className = "descripcion-tarjeta"
        span_descripcion.innerText = TARJETAS[elemento].descripcion

        articulo.appendChild(span_descripcion)
        contenedor_resumen.appendChild(articulo)

    }
}

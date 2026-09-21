
/*
Esta funcion toma la lista con los nombres de la columnas y crea las cabeceras 
de la tabla.

Pre-condicion: 
    Es necesario que se pasen por parametro la tabla que se va a modificar y 
    el listado con el nombre de las columnas que se necesita que figuren.

Pos-condicion: 
    Se crea la cabecera de la tabla.
*/
export async function crear_cabecera(tabla, columnas){
    const thead = tabla.createTHead();
    const fila = document.createElement("tr");

    columnas.forEach(function (columna){
        const th = document.createElement("th");
        th.textContent = columna;
        fila.appendChild(th);
    });
    thead.appendChild(fila);
};

/*
Esta funcion toma los datos json obtenidos desde el back y el listado de claves definidas
en el listado de estas.

Pre-condicion:
    Se debe pasar 
        - tabla a la que se le van a ingresar los datos.
        - datos debe ser una lista de diccionarios con la informacion del back (JSON).
        - claves debe ser un listado de nombres de las columnas de la base.

Pos-condicion:
    carga en la tabla dinamica todos los datos obtenidos desde el backend.
*/
export async function agregar_datos(tabla, datos,claves) {
    
    const tbody = tabla.createTBody();
    datos.forEach(function(dato) {
    
    const fila = document.createElement("tr");
    claves.forEach(function(clave) {
    
        const td = document.createElement("td");     
        if (clave === "estado") {
            const span = document.createElement("span");
            span.textContent = dato[clave];
            span.classList.add(`estado-${dato[clave].toLowerCase().replace(" ", "-")}`);
            span.classList.add(`etiqueta`)
            td.appendChild(span);
        }
        else {
            td.textContent = dato[clave];
        }  
        fila.appendChild(td);
    
    });
    
    tbody.appendChild(fila);
    });
}

/*
Esta funcion se encarga de crear la paginacion de la tabla de herramientas.

Pre-condicion:
    Se debe pasar
        - El total de registros obtenidos desde el back
        - el registro por pagina especificando la cantidad de registros que queremos que figuren en la vista

Pos-condicion:
    Crea botones conformando la paginacion de la vista.
*/
export function paginacion(total, registros_por_pagina, cargar_tabla, filtros){
    const paginas = document.getElementById("paginacion");

    paginas.innerHTML = "";
    const cantidad_de_paginas = Math.ceil(total / registros_por_pagina);
    
    for (let numero=1; numero <= cantidad_de_paginas; numero ++){
        const boton = document.createElement("button");
        boton.innerText = numero;
        boton.addEventListener("click", function(){
            filtros.pagina = numero;
            cargar_tabla();
        });
        paginas.appendChild(boton);
    };

}
/*
Esta funcion limpia los datos ingresador por mel usuario para la creacion de filtros y 
los devuelve al estado incial. 

Pre-condcion: 
    Es necesario que se le pase
        - El diccionario de filtros .
        - Pasarle la funcion que crea/actualiza la tabla.

Pos-condicion: 
    Limpia los filtros de los usuarios y vuelve a la instancia predefinida de la vista.
*/
export function limpiar_filtros(filtros, actualizar_tabla){
    filtros.pagina = 1;
    delete filtros.obra;
    delete filtros.estado;
    delete filtros.tipoherramienta;
    delete filtros.serie;
    delete filtros.fechacompra;
    actualizar_tabla();
    setear_checkbox_vherramientas();

}

/* 
Esta funcion se utiliza en conjunto con limpiar_filtros. Tomas los entrys y checkboxs y 
los setea en default.

Pre-condicion: Tiene que ser llamada desde otra funcion

Pos-condicion: Limpia los restos de los filtros
*/
function setear_checkbox_vherramientas(){

    const filtro_tipo = document.getElementById("filtro-tipo");
    const filtro_estado = document.getElementById("filtro-estado");
    const filtro_obra = document.getElementById("filtro-obra");
    const busqueda_herramientas = document.getElementById("busqueda-herramientas");

    filtro_tipo.value = "";
    filtro_estado.value = "";
    filtro_obra.value = "";
    busqueda_herramientas.value = "";

}

export function abrir_ventana(boton, popup){
    boton.addEventListener("click", function(){
        popup.showModal();
    });
}

export function cerra_ventana(boton, popup){
    boton.addEventListener("click", function(){
        popup.close();
    });
}
/**
 * Separa el numero del texto que conforman el numero de serie y le suma un valor mas para generar el siguiente 
 * serial.
 * 
 * @param {serie} serie  --> Se debe pasar el número ultimo número de serie
 * @returns {siguiente_serie} --> Devuelve el siguiente numero de serie 
 * 
 * Este metodo esta sujeto a modificacion. Se encuentra acotado a 999 registros por convencion de datos en la db
 */

export function generar_numero_serie(serie){
    const [acronimo, ultima_serie] = serie.split("-");
    const largo_del_ultima_serie = ultima_serie.length

    const ultima_serie_numero = parseInt(ultima_serie);

    const sigueinte_serie = ultima_serie_numero + 1;
    const largo_del_siguiente_serie = String(sigueinte_serie).length;

    let acronimo_serie = "";

    if (largo_del_siguiente_serie == 1) {
        acronimo_serie = acronimo + "-00" + sigueinte_serie;
    }
    else if (largo_del_siguiente_serie == 2) {
        acronimo_serie = acronimo + "-0" + sigueinte_serie;
    }
    else if (largo_del_siguiente_serie == 3) {
        acronimo_serie = acronimo + "-" + sigueinte_serie;
    }
    return acronimo_serie
}      

/**
 * Toma una fecha y la formatea
 * 
 * @param {fecha} -> Se debe pasar como argumento la fecha con el siguiente formato Sat, 11 Jul 2026 00:00:00 GMT
 * @returns {fecha_modificada} -> Devuelve la fecha formateada de manera 11/7/2026
 */
export function formatear_fecha(fecha){
    const fecha_modificada = new Date(fecha);
    return fecha_modificada.toLocaleDateString("es-AR");
}

export function separar_anio_mes_numero(fecha){
    const [dia, mes, anio] = fecha.split("/")
    return [dia, mes, anio]
}
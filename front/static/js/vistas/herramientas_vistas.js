import { obtener_obras } from "../servicios/obras.js";
import { obtener_estados } from "../servicios/estados.js";
import { obtener_tipos_herramientas } from "../servicios/tipos_herramientas.js";
import { obtener_herramientas } from "../servicios/herramientas.js";
import { CLAVES_HERRAMIENTAS, COLUMNAS_HERRAMIENTAS, REGISTRO_POR_PAGINA} from "../configuracion.js";
import { crear_cabecera, agregar_datos, paginacion, limpiar_filtros, abrir_ventana, cerra_ventana} from "../utilidades.js"

let FILTROS = {"pagina":1};

async function cargar_obras(){
    const obras = await obtener_obras();
    const filtro_obra = document.getElementById("filtro-obra");

    obras.forEach(function (obra){
        const opcion = document.createElement("option");
        opcion.value = obra.id;
        opcion.textContent = obra.nombre;

        filtro_obra.append(opcion);
    });
    filtro_obra.addEventListener("change", function(){
        FILTROS["obra"] = filtro_obra.value;
        FILTROS.pagina = 1;
        cargar_tabla_herramietas();
    });
};

async function  cargar_estados() {
    const estados = await obtener_estados()
    const filtro_estados =  document.getElementById("filtro-estado")

    estados.forEach(function(estado){
        const opcion = document.createElement("option");
        opcion.value = estado.id;
        opcion.textContent = estado.estado;
        filtro_estados.append(opcion);
    })
    filtro_estados.addEventListener("change", function(){
        FILTROS["estado"] = filtro_estados.value;
        FILTROS.pagina = 1;
        cargar_tabla_herramietas();
    });
    
};

async function  cargar_tipos_herramientas() {
    const estados = await obtener_tipos_herramientas()
    const filtro_tipos_herramientas =  document.getElementById("filtro-tipo")

    estados.forEach(function(estado){
        const opcion = document.createElement("option");
        opcion.value = estado.id;
        opcion.textContent = estado.tipos;
        filtro_tipos_herramientas.append(opcion);
    })
    filtro_tipos_herramientas.addEventListener("change", function(){
        FILTROS["tipoherramienta"] = filtro_tipos_herramientas.value;
        FILTROS.pagina = 1;
        cargar_tabla_herramietas();
    });
    
};

async function cargar_tabla_herramietas() {
    // Comunicacion con el back 
    
    const herramientas = await obtener_herramientas(FILTROS);
    const tabla = document.getElementById("tabla-herramientas");
    
    // Contador de herramietnas
    const cantidad = document.getElementById("cantidad-herramientas");
    cantidad.innerHTML = herramientas.total_registros;

    // Tabla dinamica
    tabla.innerHTML = "";

    crear_cabecera(tabla, COLUMNAS_HERRAMIENTAS);
    agregar_datos(tabla,herramientas.datos,CLAVES_HERRAMIENTAS);
    paginacion(herramientas.total_registros, REGISTRO_POR_PAGINA, cargar_tabla_herramietas, FILTROS);
};

function configurar_boton_limpiar_filtros(){
    const boton_limpiar_filtro = document.getElementById("boton-limpiar-filtros");
    
    if(!boton_limpiar_filtro){
        return;
    }
    
    boton_limpiar_filtro.addEventListener("click", function(){
        limpiar_filtros(FILTROS, cargar_tabla_herramietas);
    });
}

function abrir_nueva_herramienta(){
    const boton_abrir = document.getElementById("boton-crear");
    const boton_cerar = document.getElementById("boton-cerrar");
    const popup = document.getElementById("popup-crear-herramienta");
    abrir_ventana(boton_abrir, popup);
    cerra_ventana(boton_cerar,popup)
}

function main(){
    document.addEventListener("DOMContentLoaded", function(){
        configurar_boton_limpiar_filtros()
    })
    cargar_obras();
    cargar_estados();
    cargar_tipos_herramientas();
    cargar_tabla_herramietas();
    abrir_nueva_herramienta()
};


main()
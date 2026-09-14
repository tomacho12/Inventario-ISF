import { abrir_ventana, cerra_ventana, generar_numero_serie } from "../../utilidades.js";
import { configurar_popup_filtro_herramientas } from "../herramientas/filtropopup.js";
import { agregar_herramienta, obtener_serie_herramienta } from "../../servicios/herramientas.js"

/**
 * Configura la apertura/cierre del popup de creación de herramienta.
 */
export  function configurar_popup_crear_herramienta() {
    const boton_abrir = document.getElementById("boton-crear");
    const boton_cerrar = document.getElementById("boton-cerrar");
    const popup = document.getElementById("popup-crear-herramienta");
    const select_tipo_herramienta = document.getElementById("herramienta_popup")

    abrir_ventana(boton_abrir, popup);
    cerra_ventana(boton_cerrar, popup);
    boton_abrir.addEventListener("click", function () {
        configurar_popup_filtro_herramientas();
    });

    select_tipo_herramienta.addEventListener("change", async function (){
        const valor_seleccionado = select_tipo_herramienta.value;
        const input_serie = document.getElementById("serie");

        if (valor_seleccionado == ""){
            input_serie.value = " "
            return
        }
        const respuesta =  await obtener_serie_herramienta(valor_seleccionado);
        const nuevo_serial = generar_numero_serie(respuesta.ultimo_serial)

        if (!respuesta){
            alert("Error al obtener último número de serie.")
            return
        }
        
        
        input_serie.value = nuevo_serial
    });

    aniadir_herramienta()
}

/**
 * Funcion que añade la herramienta cargada en el formulario por parte del usuario
 */
function aniadir_herramienta(){
    try{
        const formulario = document.getElementById("formulario-crear-herramienta");
        formulario.addEventListener("submit", async function(e){
        e.preventDefault();
        
        const formdatos = new FormData(formulario);
        const datos = Object.fromEntries(formdatos.entries());
        datos.tipos_herramientas_id = parseInt(datos.tipos_herramientas_id);
        datos.estado_id = parseInt(datos.estado_id);
        datos.obra_id = parseInt(datos.obra_id);
        datos.valor = parseFloat(datos.valor);

        const respuesta = await agregar_herramienta(datos);
        if(respuesta.status != 200){
            console.log(respuesta.error);
            alert("Error al insertar nueva herramienta.");
            return;
        }

        document.getElementById("popup-crear-herramienta").close()
    })
    } catch (error){
        console.log(error)
        alert("Error al intentar igresar datos.")
    }
    
}
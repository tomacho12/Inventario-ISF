import { URL_API } from "../../configuracion.js";
import { agregar_escaneado } from "./selector_elementos_movimiento.js";

let camara = null;
let modo_camara = "environment";   // trasera; "user" es la selfie
let ocupado = false;
let ultimo = { codigo: "", momento: 0 };

async function procesar(codigo) {
    const mensaje = document.getElementById("mensaje-qr");
    if (ocupado) return;
    ocupado = true;
    try {
        const respuesta = await fetch(`${URL_API}/qr/${encodeURIComponent(codigo)}`, { credentials: "include" });
        const resultado = await respuesta.json();
        if (!respuesta.ok) {
            mensaje.textContent = resultado.error;
            return;
        }
        mensaje.textContent = await agregar_escaneado(resultado);

        const motivo = document.getElementById("campo-motivo");
        if (!motivo.value) motivo.value = "Traslado";
    } catch (error) {
        console.error("Error al leer el QR:", error);
        mensaje.textContent = "No se pudo consultar el código.";
    } finally {
        // Si el QR sigue frente a la cámara, que no vuelva a preguntar enseguida
        ultimo = { codigo, momento: Date.now() };
        ocupado = false;
    }
}

function detener() {
    camara?.getTracks().forEach(pista => pista.stop());
    camara = null;
    document.getElementById("video-qr").hidden = true;
    document.getElementById("boton-cambiar-camara").hidden = true;
    document.getElementById("boton-escanear-qr").textContent = "📷 Escanear QR";
}

function leer_cuadro(video, lienzo) {
    if (!camara) return;

    if (!ocupado && video.videoWidth) {
        lienzo.width = video.videoWidth;
        lienzo.height = video.videoHeight;
        const contexto = lienzo.getContext("2d", { willReadFrequently: true });
        contexto.drawImage(video, 0, 0);
        const imagen = contexto.getImageData(0, 0, lienzo.width, lienzo.height);
        const qr = window.jsQR(imagen.data, imagen.width, imagen.height);
        const codigo = qr?.data;

        // La cámara ve el mismo QR en muchos cuadros seguidos
        if (codigo) {
            const repetido = codigo === ultimo.codigo && Date.now() - ultimo.momento < 3000;
            ultimo = { codigo, momento: Date.now() };
            if (!repetido) procesar(codigo);
        }
    }
    requestAnimationFrame(() => leer_cuadro(video, lienzo));
}

async function alternar() {
    if (camara) return detener();

    const video = document.getElementById("video-qr");
    try {
        camara = await navigator.mediaDevices.getUserMedia({ video: { facingMode: modo_camara } });
        video.srcObject = camara;
        video.hidden = false;
        document.getElementById("boton-cambiar-camara").hidden = false;
        await video.play();
        document.getElementById("boton-escanear-qr").textContent = "Cerrar cámara";
        leer_cuadro(video, document.createElement("canvas"));
    } catch (error) {
        console.error("No se pudo abrir la cámara:", error);
        detener();
        document.getElementById("mensaje-qr").textContent = "No se pudo abrir la cámara. Escribí el código.";
    }
}

export function configurar_escaner(popup) {
    const campo = document.getElementById("campo-codigo-qr");

    document.getElementById("enlace-descargar-qr").href = `${URL_API}/qr/exportar`;
    document.getElementById("boton-escanear-qr").addEventListener("click", alternar);

    document.getElementById("boton-cambiar-camara").addEventListener("click", () => {
        modo_camara = modo_camara === "environment" ? "user" : "environment";
        detener();
        alternar();
    });

    campo.addEventListener("keydown", evento => {
        if (evento.key !== "Enter") return;
        evento.preventDefault();   // que no envíe el formulario
        const codigo = campo.value.trim().toUpperCase();
        campo.value = "";
        if (codigo) procesar(codigo);
    });

    popup.addEventListener("close", () => {
        detener();
        document.getElementById("mensaje-qr").textContent = "";
    });
}

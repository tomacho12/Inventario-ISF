import { obtener_movimientos } from "../../servicios/movimientos.js";
import { obtener_resumen_movimientos } from "../../servicios/movimientos.js";
import { crear_tarjeta } from "./tarjetas_movimientos.js";
import { crear_resumen } from "./resumen_movimiento.js";

export async function main() {
    const operaciones = await obtener_movimientos()

    for ( const dato of operaciones){
        crear_tarjeta(dato)
    }

    const resumen_movimientos = await  obtener_resumen_movimientos()
    crear_resumen(resumen_movimientos)
}


main()
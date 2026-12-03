/**
 * Claves con las que se guardan los listados en la caché (ver mostrar_rapido en
 * cache.js). Las usan las páginas y la precarga del dashboard (precarga.js):
 * tienen que ser las mismas en los dos lados para que la precarga sirva.
 */
const con_filtros = (nombre) => (filtros) => `${nombre}:${JSON.stringify(filtros)}`;

export const CLAVES = {
    herramientas: con_filtros("herramientas"),
    movimientos: con_filtros("movimientos"),
    consumibles: con_filtros("tabla-consumibles"),
    botas: con_filtros("tabla-botas"),
};

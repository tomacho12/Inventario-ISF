-- El archivo está en UTF-8: sin esto, la consola de Windows rompe los acentos
SET NAMES utf8mb4;

-- Agrega los codigos QR a una base existente, sin borrar datos. Ejecutar una sola vez.
USE inventario;

ALTER TABLE herramientas ADD COLUMN codigo VARCHAR(20);
UPDATE herramientas SET codigo = (CONCAT('ISF-H-', HEX(RANDOM_BYTES(4))));
ALTER TABLE herramientas MODIFY codigo VARCHAR(20) NOT NULL;
ALTER TABLE herramientas ALTER COLUMN codigo SET DEFAULT (CONCAT('ISF-H-', HEX(RANDOM_BYTES(4))));

ALTER TABLE consumibles ADD COLUMN codigo VARCHAR(20);
UPDATE consumibles SET codigo = (CONCAT('ISF-C-', HEX(RANDOM_BYTES(4))));
ALTER TABLE consumibles MODIFY codigo VARCHAR(20) NOT NULL;
ALTER TABLE consumibles ALTER COLUMN codigo SET DEFAULT (CONCAT('ISF-C-', HEX(RANDOM_BYTES(4))));

ALTER TABLE herramientas ADD UNIQUE (codigo);
ALTER TABLE consumibles ADD INDEX idx_consumibles_codigo (codigo);

-- Un mismo articulo comparte codigo QR en todas sus filas de stock
UPDATE consumibles c
LEFT JOIN elementos_proteccion ep ON ep.consumible_id = c.id
JOIN (
    SELECT x.tipos_consumibles_id, x.nombre, x.marca_id, x.modelo, x.unidad_medida, y.talle,
           MIN(x.codigo) AS codigo
    FROM consumibles x
    LEFT JOIN elementos_proteccion y ON y.consumible_id = x.id
    GROUP BY x.tipos_consumibles_id, x.nombre, x.marca_id, x.modelo, x.unidad_medida, y.talle
) g ON g.tipos_consumibles_id = c.tipos_consumibles_id AND g.nombre = c.nombre
   AND g.marca_id <=> c.marca_id AND g.modelo <=> c.modelo
   AND g.unidad_medida <=> c.unidad_medida AND g.talle <=> ep.talle
SET c.codigo = g.codigo;

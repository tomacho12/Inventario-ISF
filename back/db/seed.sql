-- El archivo está en UTF-8: sin esto, la consola de Windows rompe los acentos
SET NAMES utf8mb4;

USE inventario;

INSERT INTO nodos (nombre, ubicacion)
VALUES
('Casa Central', 'Buenos Aires'),
('Nodo Norte', 'San Isidro'),
('Nodo Sur', 'Quilmes');

INSERT INTO roles (rol)
VALUES
('ESTANDAR'),
('ADMINISTRADOR');

INSERT INTO estados(estado)
VALUES
('Disponible'),
('En Obra'),
('En Reparación'),
('Rota'),
('Perdida'),
('Robada');

INSERT INTO marca (nombre) VALUES
('Bosch'),
('Makita'),
('DeWalt'),
('Milwaukee'),
('Stanley'),
('Black+Decker'),
('Hilti'),
('Metabo'),
('Hitachi'),
('Hikoki'),
('Ryobi'),
('Einhell'),
('Karcher'),
('Festool'),
('Bahco'),
('Gedore'),
('Tramontina'),
('Wera'),
('Klein Tools'),
('Ingco'),
-- Calzado de seguridad
('Ombú'),
('Pampero');

INSERT INTO tipos_herramientas(tipos)
VALUES
('Taladro'),
('Amoladora'),
('Rotomartillo'),
('Soldadora'),
('Escalera'),
('Nivel Láser'),
('Atornillador Eléctrico'),
('Sierra Circular'),
('Sierra Caladora'),
('Sierra Sable'),
('Lijadora'),
('Pulidora'),
('Fresadora'),
('Cepilladora'),
('Martillo Demoledor'),
('Compresor'),
('Generador'),
('Hidrolavadora'),
('Aspiradora Industrial'),
('Mezcladora de Cemento'),
('Cortadora de Cerámica'),
('Cortadora de Hormigón'),
('Pistola de Calor'),
('Pistola de Pintura'),
('Multímetro'),
('Detector de Tensión'),
('Medidor Láser'),
('Soldador de Estaño'),
('Gato Hidráulico'),
('Prensa Hidráulica'),
('Banco de Trabajo'),
('Andamio'),
('Carretilla'),
('Hormigonera'),
('Cortadora de Pasto'),
('Desmalezadora'),
('Motosierra'),
('Hidráulica Manual'),
('Llave de Impacto'),
('Llave Neumática'),
('Extractor de Rodamientos');


INSERT INTO tipos_consumibles (tipo)
VALUES
('Herramienta de Mano'),
('Cable'),
('Balde'),
('Disco de Corte'),
('Disco de Desbaste'),
('Mecha'),
('Broca'),
('Tornillo'),
('Tarugo'),
('Tuerca'),
('Arandela'),
('Cinta'),
('Lija'),
('Electrodo'),
('Pincel'),
('Rodillo'),
-- Elementos de protección personal (EPP)
('Guantes'),
('Calzado de Seguridad'),
('Casco');

UPDATE tipos_consumibles
SET es_proteccion = TRUE
WHERE tipo IN ('Guantes', 'Calzado de Seguridad', 'Casco');

-- Usuarios de prueba: todos tienen la contraseña "admin123" (hash argon2 generado
-- con hasher_config() de utilidades.py). Solo para desarrollo y tests.
INSERT INTO usuarios (nombre,apellido,telefono,email,password_hash,rol_id,nodo_id)
VALUES
('Tomás', 'Gómez', '+54 9 11 2345-6789','tomas.gomez@example.com','$argon2id$v=19$m=65536,t=3,p=2$n5vJer3mV9XJd2ZmSrDR3A$zLfRUxRDRDmhr7CKwnU63va/5XTy9w4EZ2dJHmY8B7w',1,1),
('Juan', 'Pérez', '+54 9 11 3456-7890','juan.perez@example.com','$argon2id$v=19$m=65536,t=3,p=2$n5vJer3mV9XJd2ZmSrDR3A$zLfRUxRDRDmhr7CKwnU63va/5XTy9w4EZ2dJHmY8B7w',1,1),
('María', 'López', '+54 9 11 4567-8901','maria.lopez@example.com','$argon2id$v=19$m=65536,t=3,p=2$n5vJer3mV9XJd2ZmSrDR3A$zLfRUxRDRDmhr7CKwnU63va/5XTy9w4EZ2dJHmY8B7w',1,2),
('Lucía', 'Fernández', '+54 9 11 5678-9012','lucia.fernandez@example.com','$argon2id$v=19$m=65536,t=3,p=2$n5vJer3mV9XJd2ZmSrDR3A$zLfRUxRDRDmhr7CKwnU63va/5XTy9w4EZ2dJHmY8B7w', 1,2),
('Carlos', 'Rodríguez', '+54 9 11 6789-0123','carlos.rodriguez@example.com','$argon2id$v=19$m=65536,t=3,p=2$n5vJer3mV9XJd2ZmSrDR3A$zLfRUxRDRDmhr7CKwnU63va/5XTy9w4EZ2dJHmY8B7w',1,3),
('Ana', 'Martínez', '+54 9 11 7890-1234','ana.martinez@example.com', '$argon2id$v=19$m=65536,t=3,p=2$n5vJer3mV9XJd2ZmSrDR3A$zLfRUxRDRDmhr7CKwnU63va/5XTy9w4EZ2dJHmY8B7w',1, 3),
('Javier', 'Sánchez', '+54 9 11 8901-2345','javier.sanchez@example.com','$argon2id$v=19$m=65536,t=3,p=2$n5vJer3mV9XJd2ZmSrDR3A$zLfRUxRDRDmhr7CKwnU63va/5XTy9w4EZ2dJHmY8B7w',1,1),
('Sofía', 'Díaz', '+54 9 11 9012-3456','sofia.diaz@example.com','$argon2id$v=19$m=65536,t=3,p=2$n5vJer3mV9XJd2ZmSrDR3A$zLfRUxRDRDmhr7CKwnU63va/5XTy9w4EZ2dJHmY8B7w', 1,2),
('Martín', 'Ruiz', '+54 9 11 0123-4567','martin.ruiz@example.com','$argon2id$v=19$m=65536,t=3,p=2$n5vJer3mV9XJd2ZmSrDR3A$zLfRUxRDRDmhr7CKwnU63va/5XTy9w4EZ2dJHmY8B7w',1,3),
('Valentina', 'Torres', '+54 9 11 1234-5678', 'valentina.torres@example.com','$argon2id$v=19$m=65536,t=3,p=2$n5vJer3mV9XJd2ZmSrDR3A$zLfRUxRDRDmhr7CKwnU63va/5XTy9w4EZ2dJHmY8B7w',1,1),
('Administrador', 'Sistema', NULL,'admin@example.com','$argon2id$v=19$m=65536,t=3,p=2$n5vJer3mV9XJd2ZmSrDR3A$zLfRUxRDRDmhr7CKwnU63va/5XTy9w4EZ2dJHmY8B7w',2,1);

INSERT INTO obras(nombre,ubicacion,fecha_inicio,fecha_fin,nodo_id)
VALUES
('Depósito Central','Av. Siempre Viva 123',NULL,NULL,1),
('Obra Hospital','Buenos Aires','2026-01-10', NULL,1),
('Obra Escuela','Rosario','2026-03-05',NULL,2),
('Taller','Depósito Central',NULL,NULL,1),
('Obra Norte','San Isidro','2026-04-10',NULL,2),
('Obra Sur','Quilmes','2026-05-15',NULL,3),
-- Depositos de los nodos 2 y 3 (el del nodo 1 es el Depósito Central)
('Depósito Norte','Rosario',NULL,NULL,2),
('Depósito Sur','Quilmes',NULL,NULL,3);


INSERT INTO herramientas(tipos_herramientas_id,marca_id,modelo,serie,fecha_compra,valor,estados_id,obras_id,nodo_id,comentarios)
VALUES
(1, 1, 'GSB13RE', 'TAL-001','2025-01-15', 180000, 2, 2, 1, ''),
(1, 2, 'HP1630', 'TAL-002','2025-02-10', 195000, 1, 1, 1, ''),
(2, 1, 'GWS850', 'AMO-001','2025-01-20', 155000, 2, 3, 2, ''),
(2, 3, 'DWE402', 'AMO-002','2025-04-15', 170000, 4, 4, 1,'Esperando reparación'),
(3, 2, 'HR2470', 'ROT-001','2025-03-01', 350000, 2, 2, 1, ''),
(4, 4, 'MIG250', 'SOL-001','2025-02-15', 420000, 1, 1, 1, ''),
(5, 5, '6m', 'ESC-001','2024-12-01', 90000, 2, 3, 2, ''),
(6, 1, 'GLL3', 'LAS-001','2025-05-20', 285000, 5, NULL, 3,'Extraviado'),
(1, 3, 'GSB16RE', 'TAL-003','2025-03-12', 210000, 2, 2, 1, ''),
(1, 1, 'GBM13RE', 'TAL-004','2025-04-05', 175000, 1, 1, 1, ''),
(1, 2, 'HP1640', 'TAL-005','2025-05-18', 220000, 2, 3, 2, ''),
(1, 4, 'DW505', 'TAL-006','2025-06-10', 245000, 1, 4, 1, ''),
(1, 5, 'PDH26', 'TAL-007','2025-07-02', 230000, 2, 2, 1, ''),
(1, 1, 'GSB550', 'TAL-008','2025-07-20', 160000, 3, 1, 1,'En revisión técnica'),
(1, 3, 'DWD014', 'TAL-009','2025-08-15', 260000, 2, 3, 2, ''),
(2, 1, 'GWS750', 'AMO-003','2025-02-25', 145000, 1, 1, 1, ''),
(2, 2, 'GWS9-125', 'AMO-004','2025-03-18', 185000, 2, 2, 1, ''),
(2, 4, 'DWE4120', 'AMO-005','2025-05-01', 210000, 2, 4, 1, ''),
(2, 5, 'AG125', 'AMO-006','2025-06-22', 135000, 1, 3, 2, ''),
(2, 3, 'DWE4214', 'AMO-007','2025-07-11', 225000, 3, 2, 1,'En mantenimiento'),
(2, 1, 'GWS700', 'AMO-008','2025-08-03', 150000, 2, 1, 1, ''),
(2, 2, 'GWS1400', 'AMO-009','2025-08-25', 280000, 4, 3, 2,'Disco dañado'),
(3, 1, 'GBH2-24', 'ROT-002','2025-01-30', 320000, 1, 1, 1, ''),
(3, 3, 'D25133K', 'ROT-003','2025-02-22', 380000, 2, 2, 1, ''),
(3, 2, 'HR2630', 'ROT-004','2025-04-12', 410000, 2, 4, 1, ''),
(3, 4, 'D25143K', 'ROT-005','2025-05-08', 395000, 1, 3, 2, ''),
(3, 5, 'RH850', 'ROT-006','2025-06-14', 290000, 2, 2, 1, ''),
(3, 1, 'GBH18V', 'ROT-007','2025-07-25', 450000, 3, 1, 1,'Requiere mantenimiento'),
(3, 3, 'DCH273', 'ROT-008','2025-08-18', 480000, 2, 4, 1, ''),
(4, 1, 'MIG200', 'SOL-002','2025-01-18', 390000, 1, 1, 1, ''),
(4, 2, 'MIG180', 'SOL-003','2025-03-05', 350000, 2, 2, 1, ''),
(4, 3, 'MIG200S', 'SOL-004','2025-04-20', 410000, 2, 3, 2, ''),
(4, 4, 'MIG250A', 'SOL-005','2025-05-15', 460000, 1, 4, 1, ''),
(4, 5, 'MIG220', 'SOL-006','2025-06-30', 430000, 3, 2, 1,'En mantenimiento'),
(4, 1, 'MIG210', 'SOL-007','2025-07-18', 415000, 2, 1, 1, ''),
(4, 3, 'MIG300', 'SOL-008','2025-08-10', 520000, 4, 3, 2,'Falla en alimentación'),
(5, 1, '5m', 'ESC-002','2024-11-15', 75000, 1, 1, 1, ''),
(5, 2, '7m', 'ESC-003','2025-01-10', 110000, 2, 2, 1, ''),
(5, 3, '6m', 'ESC-004','2025-02-28', 95000, 2, 3, 2, ''),
(5, 4, '8m', 'ESC-005','2025-04-08', 140000, 1, 4, 1, ''),
(5, 5, '4m', 'ESC-006','2025-05-25', 65000, 2, 1, 1, ''),
(5, 1, '10m', 'ESC-007','2025-06-18', 175000, 3, 2, 1,'Revisión de estructura'),
(5, 2, '6m', 'ESC-008','2025-07-30', 100000, 2, 4, 1, ''),
(6, 1, 'GLL2', 'LAS-002','2025-01-25', 230000, 1, 1, 1, ''),
(6, 2, 'GLL3-80', 'LAS-003','2025-03-15', 310000, 2, 2, 1, ''),
(6, 3, 'DW088K', 'LAS-004','2025-04-25', 275000, 2, 3, 2, ''),
(6, 4, 'DW089K', 'LAS-005','2025-05-30', 340000, 1, 4, 1, ''),
(6, 5, 'LL3', 'LAS-006','2025-06-25', 250000, 2, 1, 1, ''),
(6, 1, 'GLL30', 'LAS-007','2025-07-15', 195000, 3, 2, 1,'Calibración pendiente'),
(6, 2, 'GLL50', 'LAS-008','2025-08-05', 360000, 2, 3, 2, '');

INSERT INTO consumibles (
    tipos_consumibles_id,
    marca_id,
    nombre,
    modelo,
    cantidad,
    unidad_medida,
    obras_id,
    nodo_id,
    comentarios
)
VALUES
(1, 17, 'Martillo de mano', 'M-500', 12, 'unidad', 1, 1, ''),
(1, 15, 'Pinza universal', 'P-180', 15, 'unidad', 1, 1, ''),
(1, 16, 'Llave ajustable', 'L-12', 10, 'unidad', 1, 1, ''),
(2, NULL, 'Cable unipolar 2.5mm', NULL, 500, 'metros', 1, 1, ''),
(2, NULL, 'Cable unipolar 4mm', NULL, 350, 'metros', 3, 2, ''),
(2, NULL, 'Cable taller 3x2.5mm', NULL, 200, 'metros', 6, 3, ''),
(3, NULL, 'Balde plástico 20L', NULL, 25, 'unidad', 1, 1, ''),
(3, NULL, 'Balde plástico 10L', NULL, 15, 'unidad', 3, 2, ''),
(4, 1, 'Disco de corte 115mm', 'Standard', 80, 'unidad', 1, 1, ''),
(4, 3, 'Disco de corte 125mm', 'Professional', 65, 'unidad', 3, 2, ''),
(5, 1, 'Disco de desbaste 115mm', 'Standard', 45, 'unidad', 1, 1, ''),
(6, 1, 'Mecha para concreto 8mm', NULL, 100, 'unidad', 1, 1, ''),
(6, 2, 'Mecha para concreto 10mm', NULL, 60, 'unidad', 3, 2, ''),
(7, 7, 'Broca SDS Plus 12mm', NULL, 35, 'unidad', 6, 3, ''),
(8, NULL, 'Tornillo autoperforante 8x1', NULL, 1000, 'unidad', 1, 1, ''),
(9, NULL, 'Tarugo Fischer 8mm', NULL, 800, 'unidad', 3, 2, ''),
(12, NULL, 'Cinta aisladora negra', NULL, 100, 'unidad', 1, 1, ''),
(13, 1, 'Lija grano 80', NULL, 100, 'unidad', 1, 1, ''),
(14, NULL, 'Electrodo 2.5mm', NULL, 500, 'unidad', 3, 2, ''),
(15, NULL, 'Pincel 2 pulgadas', NULL, 30, 'unidad', 6, 3, ''),
(16, NULL, 'Rodillo 22cm', NULL, 20, 'unidad', 6, 3, ''),
(17, NULL, 'Guantes de trabajo', NULL, 100, 'unidad', 1, 1, ''),
(18, 21, 'Bota de seguridad', 'Francés', 5, 'par', 1, 1, ''),
(18, 21, 'Bota de seguridad', 'Francés', 8, 'par', 1, 1, ''),
(18, 21, 'Bota de seguridad', 'Francés', 10, 'par', 2, 1, ''),
(18, 22, 'Bota de seguridad', 'P41', 6, 'par', 3, 2, ''),
(18, 22, 'Bota de seguridad', 'P41', 9, 'par', 3, 2, ''),
(18, 21, 'Bota de seguridad', 'Cobalto', 4, 'par', 5, 2, ''),
(18, 22, 'Bota de seguridad', 'P91', 7, 'par', 6, 3, ''),
(18, 22, 'Bota de seguridad', 'P91', 6, 'par', 6, 3, ''),
(18, 21, 'Bota de seguridad', 'Krypton', 5, 'par', 6, 3, ''),
(19, NULL, 'Casco de seguridad', NULL, 20, 'unidad', 1, 1, '');

-- Todos los consumibles de tipos con es_proteccion = TRUE
INSERT INTO elementos_proteccion (consumible_id, talle)
VALUES
(22, NULL),  -- guantes, sin talle por ahora
(23, '40'),
(24, '41'),
(25, '42'),
(26, '41'),
(27, '42'),
(28, '43'),
(29, '40'),
(30, '42'),
(31, '44'),
(32, NULL);  -- casco

-- Historial de prueba coherente: cada herramienta y cada stock llega a donde esta
-- hoy a traves de sus movimientos (ingreso -> asignacion -> traslados -> bajas).
INSERT INTO movimientos
    (id, fecha, ubicacion_origen, ubicacion_destino, colaborador, nodo_id, motivo, comentario, estado_baja_id)
VALUES
(1, '2026-09-01', NULL, 1, 1, 1, 'Ingreso', 'Alta inicial de herramientas', NULL),
(2, '2026-09-01', NULL, 7, 3, 2, 'Ingreso', 'Alta inicial de herramientas', NULL),
(3, '2026-09-01', NULL, 8, 5, 3, 'Ingreso', 'Alta inicial de herramientas', NULL),
(4, '2026-09-01', NULL, 1, 1, 1, 'Ingreso', 'Alta inicial de consumibles', NULL),
(5, '2026-09-01', NULL, 2, 1, 1, 'Ingreso', 'Alta inicial de consumibles', NULL),
(6, '2026-09-01', NULL, 3, 3, 2, 'Ingreso', 'Alta inicial de consumibles', NULL),
(7, '2026-09-01', NULL, 5, 3, 2, 'Ingreso', 'Alta inicial de consumibles', NULL),
(8, '2026-09-01', NULL, 6, 5, 3, 'Ingreso', 'Alta inicial de consumibles', NULL),
(9, '2026-09-05', 1, 2, 1, 1, 'Asignación', 'Equipamiento de obra', NULL),
(10, '2026-09-05', 1, 4, 1, 1, 'Asignación', 'Equipamiento de obra', NULL),
(11, '2026-09-05', 7, 3, 3, 2, 'Asignación', 'Equipamiento de obra', NULL),
(12, '2026-09-05', 8, 6, 5, 3, 'Asignación', 'Equipamiento de obra', NULL),
(13, '2026-09-10', 1, 2, 1, 1, 'Traslado', 'Refuerzo temporal en la obra', NULL),
(14, '2026-09-15', 2, NULL, 2, 1, 'Baja', 'Entrega de calzado al personal', NULL),
(15, '2026-09-20', 2, 1, 1, 1, 'Devolución', 'Devolución al depósito', NULL),
(16, '2026-09-25', 6, NULL, 5, 3, 'Baja', 'No se encontró al cerrar la jornada', 5);

INSERT INTO movimientos_herramientas (movimiento_id, herramienta_id)
VALUES
(1, 1),
(1, 2),
(1, 4),
(1, 5),
(1, 6),
(1, 9),
(1, 10),
(1, 12),
(1, 13),
(1, 14),
(1, 16),
(1, 17),
(1, 18),
(1, 20),
(1, 21),
(1, 23),
(1, 24),
(1, 25),
(1, 27),
(1, 28),
(1, 29),
(1, 30),
(1, 31),
(1, 33),
(1, 34),
(1, 35),
(1, 37),
(1, 38),
(1, 40),
(1, 41),
(1, 42),
(1, 43),
(1, 44),
(1, 45),
(1, 47),
(1, 48),
(1, 49),
(2, 3),
(2, 7),
(2, 11),
(2, 15),
(2, 19),
(2, 22),
(2, 26),
(2, 32),
(2, 36),
(2, 39),
(2, 46),
(2, 50),
(3, 8),
(9, 1),
(9, 5),
(9, 9),
(9, 13),
(9, 17),
(9, 20),
(9, 24),
(9, 27),
(9, 31),
(9, 34),
(9, 38),
(9, 42),
(9, 45),
(9, 49),
(10, 4),
(10, 12),
(10, 18),
(10, 25),
(10, 29),
(10, 33),
(10, 40),
(10, 43),
(10, 47),
(11, 3),
(11, 7),
(11, 11),
(11, 15),
(11, 19),
(11, 22),
(11, 26),
(11, 32),
(11, 36),
(11, 39),
(11, 46),
(11, 50),
(12, 8),
(13, 2),
(13, 6),
(15, 2),
(15, 6),
(16, 8);

INSERT INTO movimientos_consumibles (movimiento_id, consumible_id, cantidad)
VALUES
(4, 1, 12),
(4, 2, 15),
(4, 3, 10),
(4, 4, 500),
(4, 7, 25),
(4, 9, 80),
(4, 11, 45),
(4, 12, 100),
(4, 15, 1000),
(4, 17, 100),
(4, 18, 100),
(4, 22, 100),
(4, 23, 5),
(4, 24, 8),
(4, 32, 20),
(5, 25, 12),
(6, 5, 350),
(6, 8, 15),
(6, 10, 65),
(6, 13, 60),
(6, 16, 800),
(6, 19, 500),
(6, 26, 6),
(6, 27, 9),
(7, 28, 4),
(8, 6, 200),
(8, 14, 35),
(8, 20, 30),
(8, 21, 20),
(8, 29, 7),
(8, 30, 6),
(8, 31, 5),
(14, 25, 2);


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

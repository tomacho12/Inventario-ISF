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
('En Reparacion'),
('Rota'),
('Perdida');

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
('Ingco');

INSERT INTO tipos_herramientas(tipos)
VALUES
('Taladro'),
('Amoladora'),
('Rotomartillo'),
('Soldadora'),
('Escalera'),
('Nivel Laser'),
('Atornillador Electrico'),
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
('Cortadora de Ceramica'),
('Cortadora de Hormigon'),
('Pistola de Calor'),
('Pistola de Pintura'),
('Multimetro'),
('Detector de Tension'),
('Medidor Laser'),
('Soldador de Estaño'),
('Gato Hidraulico'),
('Prensa Hidraulica'),
('Banco de Trabajo'),
('Andamio'),
('Carretilla'),
('Hormigonera'),
('Cortadora de Pasto'),
('Desmalezadora'),
('Motosierra'),
('Hidraulica Manual'),
('Llave de Impacto'),
('Llave Neumatica'),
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
('Elemento de Proteccion');

INSERT INTO usuarios (nombre,apellido,telefono,email,password_hash,rol_id,nodo_id)
VALUES
('Tomas', 'Gomez', '+54 9 11 2345-6789','tomas.gomez@example.com','HASH_ARGON',1,1),
('Juan', 'Perez', '+54 9 11 3456-7890','juan.perez@example.com','HASH_ARGON',1,1),
('Maria', 'Lopez', '+54 9 11 4567-8901','maria.lopez@example.com','HASH_ARGON',1,2),
('Lucia', 'Fernandez', '+54 9 11 5678-9012','lucia.fernandez@example.com','HASH_ARGON', 1,2),
('Carlos', 'Rodriguez', '+54 9 11 6789-0123','carlos.rodriguez@example.com','HASH_ARGON',1,3),
('Ana', 'Martinez', '+54 9 11 7890-1234','ana.martinez@example.com', 'HASH_ARGON',1, 3),
('Javier', 'Sanchez', '+54 9 11 8901-2345','javier.sanchez@example.com','HASH_ARGON',1,1),
('Sofia', 'Diaz', '+54 9 11 9012-3456','sofia.diaz@example.com','HASH_ARGON', 1,2),
('Martin', 'Ruiz', '+54 9 11 0123-4567','martin.ruiz@example.com','HASH_ARGON',1,3),
('Valentina', 'Torres', '+54 9 11 1234-5678', 'valentina.torres@example.com','HASH_ARGON',1,1),
('Administrador', 'Sistema', NULL,'admin@example.com','HASH_ARGON',2,1);

INSERT INTO obras(nombre,ubicacion,fecha_inicio,fecha_fin,nodo_id)
VALUES
('Deposito Central','Av. Siempre Viva 123',NULL,NULL,1),
('Obra Hospital','Buenos Aires','2026-01-10', NULL,1),
('Obra Escuela','Rosario','2026-03-05',NULL,2),
('Taller','Deposito Central',NULL,NULL,1),
('Obra Norte','San Isidro','2026-04-10',NULL,2),
('Obra Sur','Quilmes','2026-05-15',NULL,3);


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

INSERT INTO zapatillas (marca_id,modelo,talle,cantidad,estados_id,obras_id,nodo_id,comentarios)
VALUES
(1, 'Work Pro', '40', 5, 1, 1, 1, ''),
(1, 'Work Pro', '41', 8, 1, 1, 1, ''),
(1, 'Work Pro', '42', 10, 1, 2, 1, ''),
(2, 'Safety Max', '41', 6, 1, 3, 2, ''),
(2, 'Safety Max', '42', 9, 1, 3, 2, ''),
(3, 'Industrial X', '43', 4, 1, 5, 2, ''),
(5, 'Steel Pro', '40', 7, 1, 6, 3, ''),
(5, 'Steel Pro', '42', 6, 1, 6, 3, ''),
(4, 'Worker Plus', '44', 5, 1, 6, 3, '');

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
(17, NULL, 'Guantes de trabajo', NULL, 100, 'unidad', 1, 1, '');

INSERT INTO movimientos
    (operacion, herramientas_id, fecha, ubicacion_origen, ubicacion_destino, colaborador, nodo_id, motivo, comentario)
VALUES
    (1, 1, '2026-08-01', NULL, 1, 1, 1, 'Ingreso', 'Ingreso de herramienta a obra'),
    (2, 2, '2026-08-02', NULL, 2, 2, 2, 'Asignación', 'Asignación de herramienta a obra'),
    (3, 3, '2026-08-03', 1, 3, 3, 3, 'Traslado', 'Traslado de herramienta entre obras'),
    (4, 4, '2026-08-04', 2, 1, 1, 1, 'Traslado', 'Cambio de ubicación'),
    (5, 5, '2026-08-05', 3, NULL, 2, 2, 'Devolución', 'Devolución al depósito'),

    (6, 6, '2026-08-06', NULL, 3, 3, 3, 'Ingreso', 'Ingreso de herramienta a obra'),
    (7, 7, '2026-08-07', 1, 2, 1, 1, 'Traslado', 'Traslado por cambio de frente de trabajo'),
    (8, 8, '2026-08-08', 2, 3, 2, 2, 'Traslado', 'Movimiento entre obras'),
    (9, 9, '2026-08-09', 3, NULL, 3, 3, 'Devolución', 'Herramienta devuelta al depósito'),
    (10, 10, '2026-08-10', NULL, 1, 1, 1, 'Asignación', 'Asignación inicial'),

    (11, 11, '2026-08-11', 1, 2, 2, 2, 'Traslado', 'Traslado de herramienta'),
    (12, 12, '2026-08-12', 2, 1, 3, 3, 'Traslado', 'Retorno a obra anterior'),
    (13, 13, '2026-08-13', 1, 3, 1, 1, 'Traslado', 'Cambio de obra'),
    (14, 14, '2026-08-14', 3, NULL, 2, 2, 'Devolución', 'Devolución al depósito'),
    (15, 15, '2026-08-15', NULL, 2, 3, 3, 'Asignación', 'Nueva asignación'),

    (16, 16, '2026-08-16', 2, 3, 1, 1, 'Traslado', 'Traslado a otra obra'),
    (17, 17, '2026-08-17', 3, 1, 2, 2, 'Traslado', 'Cambio de ubicación'),
    (18, 18, '2026-08-18', 1, NULL, 3, 3, 'Devolución', 'Retorno al depósito'),
    (19, 19, '2026-08-19', NULL, 3, 1, 1, 'Ingreso', 'Ingreso a obra'),
    (20, 20, '2026-08-20', 3, 2, 2, 2, 'Traslado', 'Traslado entre obras'),

    (21, 1, '2026-08-21', 2, 1, 3, 3, 'Traslado', 'Cambio de ubicación'),
    (22, 2, '2026-08-22', 1, NULL, 1, 1, 'Devolución', 'Devolución al depósito'),
    (23, 3, '2026-08-23', NULL, 2, 2, 2, 'Asignación', 'Asignación a obra'),
    (24, 4, '2026-08-24', 2, 3, 3, 3, 'Traslado', 'Traslado por planificación de obra'),
    (25, 5, '2026-08-25', 3, 1, 1, 1, 'Traslado', 'Cambio de destino'),

    (26, 6, '2026-08-26', 1, NULL, 2, 2, 'Devolución', 'Herramienta devuelta'),
    (27, 7, '2026-08-27', NULL, 3, 3, 3, 'Asignación', 'Asignación a obra'),
    (28, 8, '2026-08-28', 3, 2, 1, 1, 'Traslado', 'Movimiento entre obras'),
    (29, 9, '2026-08-29', 2, 1, 2, 2, 'Traslado', 'Reubicación de herramienta'),
    (30, 10, '2026-08-30', 1, NULL, 3, 3, 'Devolución', 'Retorno al depósito'),

    (31, 11, '2026-09-01', NULL, 1, 1, 1, 'Ingreso', 'Ingreso de herramienta'),
    (32, 12, '2026-09-02', 1, 3, 2, 2, 'Traslado', 'Traslado a obra'),
    (33, 13, '2026-09-03', 3, 2, 3, 3, 'Traslado', 'Cambio de ubicación'),
    (34, 14, '2026-09-04', 2, NULL, 1, 1, 'Devolución', 'Devolución al depósito'),
    (35, 15, '2026-09-05', NULL, 3, 2, 2, 'Asignación', 'Asignación de herramienta'),

    (36, 16, '2026-09-06', 3, 1, 3, 3, 'Traslado', 'Traslado entre obras'),
    (37, 17, '2026-09-07', 1, 2, 1, 1, 'Traslado', 'Cambio de frente de trabajo'),
    (38, 18, '2026-09-08', 2, NULL, 2, 2, 'Devolución', 'Retorno al depósito'),
    (39, 19, '2026-09-09', NULL, 1, 3, 3, 'Asignación', 'Nueva asignación'),
    (40, 20, '2026-09-10', 1, 3, 1, 1, 'Traslado', 'Traslado a otra obra'),

    (41, 1, '2026-09-11', 3, 2, 2, 2, 'Traslado', 'Reubicación de herramienta'),
    (42, 2, '2026-09-12', 2, NULL, 3, 3, 'Devolución', 'Devolución al depósito'),
    (43, 3, '2026-09-13', NULL, 2, 1, 1, 'Asignación', 'Asignación de herramienta'),
    (44, 4, '2026-09-14', 2, 3, 2, 2, 'Traslado', 'Traslado de herramienta'),
    (45, 5, '2026-09-15', 3, 1, 3, 3, 'Traslado', 'Cambio de ubicación'),

    (46, 6, '2026-09-16', 1, NULL, 1, 1, 'Devolución', 'Herramienta devuelta al depósito'),
    (47, 7, '2026-09-17', NULL, 3, 2, 2, 'Ingreso', 'Ingreso de herramienta a obra'),
    (48, 8, '2026-09-18', 3, 2, 3, 3, 'Traslado', 'Traslado entre obras'),
    (49, 9, '2026-09-19', 2, 1, 1, 1, 'Traslado', 'Reubicación de herramienta'),
    (50, 10, '2026-09-20', 1, NULL, 2, 2, 'Devolución', 'Retorno de herramienta al depósito');
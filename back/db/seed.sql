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
-- Elementos de proteccion personal (EPP)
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
('Tomas', 'Gomez', '+54 9 11 2345-6789','tomas.gomez@example.com','$argon2id$v=19$m=65536,t=3,p=2$n5vJer3mV9XJd2ZmSrDR3A$zLfRUxRDRDmhr7CKwnU63va/5XTy9w4EZ2dJHmY8B7w',1,1),
('Juan', 'Perez', '+54 9 11 3456-7890','juan.perez@example.com','$argon2id$v=19$m=65536,t=3,p=2$n5vJer3mV9XJd2ZmSrDR3A$zLfRUxRDRDmhr7CKwnU63va/5XTy9w4EZ2dJHmY8B7w',1,1),
('Maria', 'Lopez', '+54 9 11 4567-8901','maria.lopez@example.com','$argon2id$v=19$m=65536,t=3,p=2$n5vJer3mV9XJd2ZmSrDR3A$zLfRUxRDRDmhr7CKwnU63va/5XTy9w4EZ2dJHmY8B7w',1,2),
('Lucia', 'Fernandez', '+54 9 11 5678-9012','lucia.fernandez@example.com','$argon2id$v=19$m=65536,t=3,p=2$n5vJer3mV9XJd2ZmSrDR3A$zLfRUxRDRDmhr7CKwnU63va/5XTy9w4EZ2dJHmY8B7w', 1,2),
('Carlos', 'Rodriguez', '+54 9 11 6789-0123','carlos.rodriguez@example.com','$argon2id$v=19$m=65536,t=3,p=2$n5vJer3mV9XJd2ZmSrDR3A$zLfRUxRDRDmhr7CKwnU63va/5XTy9w4EZ2dJHmY8B7w',1,3),
('Ana', 'Martinez', '+54 9 11 7890-1234','ana.martinez@example.com', '$argon2id$v=19$m=65536,t=3,p=2$n5vJer3mV9XJd2ZmSrDR3A$zLfRUxRDRDmhr7CKwnU63va/5XTy9w4EZ2dJHmY8B7w',1, 3),
('Javier', 'Sanchez', '+54 9 11 8901-2345','javier.sanchez@example.com','$argon2id$v=19$m=65536,t=3,p=2$n5vJer3mV9XJd2ZmSrDR3A$zLfRUxRDRDmhr7CKwnU63va/5XTy9w4EZ2dJHmY8B7w',1,1),
('Sofia', 'Diaz', '+54 9 11 9012-3456','sofia.diaz@example.com','$argon2id$v=19$m=65536,t=3,p=2$n5vJer3mV9XJd2ZmSrDR3A$zLfRUxRDRDmhr7CKwnU63va/5XTy9w4EZ2dJHmY8B7w', 1,2),
('Martin', 'Ruiz', '+54 9 11 0123-4567','martin.ruiz@example.com','$argon2id$v=19$m=65536,t=3,p=2$n5vJer3mV9XJd2ZmSrDR3A$zLfRUxRDRDmhr7CKwnU63va/5XTy9w4EZ2dJHmY8B7w',1,3),
('Valentina', 'Torres', '+54 9 11 1234-5678', 'valentina.torres@example.com','$argon2id$v=19$m=65536,t=3,p=2$n5vJer3mV9XJd2ZmSrDR3A$zLfRUxRDRDmhr7CKwnU63va/5XTy9w4EZ2dJHmY8B7w',1,1),
('Administrador', 'Sistema', NULL,'admin@example.com','$argon2id$v=19$m=65536,t=3,p=2$n5vJer3mV9XJd2ZmSrDR3A$zLfRUxRDRDmhr7CKwnU63va/5XTy9w4EZ2dJHmY8B7w',2,1);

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

INSERT INTO movimientos
    (operacion, herramientas_id, fecha, ubicacion_origen, ubicacion_destino, colaborador, nodo_id, motivo, comentario)
VALUES

-- Operación 51: 5 herramientas
(51, 1, '2026-09-21', 1, 2, 1, 1, 'Traslado', 'Traslado de herramientas a obra'),
(51, 2, '2026-09-21', 1, 2, 1, 1, 'Traslado', 'Traslado de herramientas a obra'),
(51, 3, '2026-09-21', 1, 2, 1, 1, 'Traslado', 'Traslado de herramientas a obra'),
(51, 4, '2026-09-21', 1, 2, 1, 1, 'Traslado', 'Traslado de herramientas a obra'),
(51, 5, '2026-09-21', 1, 2, 1, 1, 'Traslado', 'Traslado de herramientas a obra'),

-- Operación 52: 8 herramientas
(52, 6, '2026-09-22', NULL, 3, 2, 2, 'Asignación', 'Equipamiento inicial de obra'),
(52, 7, '2026-09-22', NULL, 3, 2, 2, 'Asignación', 'Equipamiento inicial de obra'),
(52, 8, '2026-09-22', NULL, 3, 2, 2, 'Asignación', 'Equipamiento inicial de obra'),
(52, 9, '2026-09-22', NULL, 3, 2, 2, 'Asignación', 'Equipamiento inicial de obra'),
(52, 10, '2026-09-22', NULL, 3, 2, 2, 'Asignación', 'Equipamiento inicial de obra'),
(52, 11, '2026-09-22', NULL, 3, 2, 2, 'Asignación', 'Equipamiento inicial de obra'),
(52, 12, '2026-09-22', NULL, 3, 2, 2, 'Asignación', 'Equipamiento inicial de obra'),
(52, 13, '2026-09-22', NULL, 3, 2, 2, 'Asignación', 'Equipamiento inicial de obra'),

-- Operación 53: 10 herramientas
(53, 1, '2026-09-23', 2, 3, 3, 3, 'Traslado', 'Traslado masivo por cambio de frente de trabajo'),
(53, 2, '2026-09-23', 2, 3, 3, 3, 'Traslado', 'Traslado masivo por cambio de frente de trabajo'),
(53, 3, '2026-09-23', 2, 3, 3, 3, 'Traslado', 'Traslado masivo por cambio de frente de trabajo'),
(53, 4, '2026-09-23', 2, 3, 3, 3, 'Traslado', 'Traslado masivo por cambio de frente de trabajo'),
(53, 5, '2026-09-23', 2, 3, 3, 3, 'Traslado', 'Traslado masivo por cambio de frente de trabajo'),
(53, 6, '2026-09-23', 2, 3, 3, 3, 'Traslado', 'Traslado masivo por cambio de frente de trabajo'),
(53, 7, '2026-09-23', 2, 3, 3, 3, 'Traslado', 'Traslado masivo por cambio de frente de trabajo'),
(53, 8, '2026-09-23', 2, 3, 3, 3, 'Traslado', 'Traslado masivo por cambio de frente de trabajo'),
(53, 9, '2026-09-23', 2, 3, 3, 3, 'Traslado', 'Traslado masivo por cambio de frente de trabajo'),
(53, 10, '2026-09-23', 2, 3, 3, 3, 'Traslado', 'Traslado masivo por cambio de frente de trabajo'),

-- Operación 54: 6 herramientas
(54, 11, '2026-09-24', 3, NULL, 1, 1, 'Devolución', 'Devolución de herramientas al depósito'),
(54, 12, '2026-09-24', 3, NULL, 1, 1, 'Devolución', 'Devolución de herramientas al depósito'),
(54, 13, '2026-09-24', 3, NULL, 1, 1, 'Devolución', 'Devolución de herramientas al depósito'),
(54, 14, '2026-09-24', 3, NULL, 1, 1, 'Devolución', 'Devolución de herramientas al depósito'),
(54, 15, '2026-09-24', 3, NULL, 1, 1, 'Devolución', 'Devolución de herramientas al depósito'),
(54, 16, '2026-09-24', 3, NULL, 1, 1, 'Devolución', 'Devolución de herramientas al depósito'),

-- Operación 55: 12 herramientas
(55, 1, '2026-09-25', NULL, 1, 2, 2, 'Ingreso', 'Ingreso masivo de herramientas'),
(55, 2, '2026-09-25', NULL, 1, 2, 2, 'Ingreso', 'Ingreso masivo de herramientas'),
(55, 3, '2026-09-25', NULL, 1, 2, 2, 'Ingreso', 'Ingreso masivo de herramientas'),
(55, 4, '2026-09-25', NULL, 1, 2, 2, 'Ingreso', 'Ingreso masivo de herramientas'),
(55, 5, '2026-09-25', NULL, 1, 2, 2, 'Ingreso', 'Ingreso masivo de herramientas'),
(55, 6, '2026-09-25', NULL, 1, 2, 2, 'Ingreso', 'Ingreso masivo de herramientas'),
(55, 7, '2026-09-25', NULL, 1, 2, 2, 'Ingreso', 'Ingreso masivo de herramientas'),
(55, 8, '2026-09-25', NULL, 1, 2, 2, 'Ingreso', 'Ingreso masivo de herramientas'),
(55, 9, '2026-09-25', NULL, 1, 2, 2, 'Ingreso', 'Ingreso masivo de herramientas'),
(55, 10, '2026-09-25', NULL, 1, 2, 2, 'Ingreso', 'Ingreso masivo de herramientas'),
(55, 11, '2026-09-25', NULL, 1, 2, 2, 'Ingreso', 'Ingreso masivo de herramientas'),
(55, 12, '2026-09-25', NULL, 1, 2, 2, 'Ingreso', 'Ingreso masivo de herramientas');
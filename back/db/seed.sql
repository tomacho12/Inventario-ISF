USE inventario;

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
('Nivel Laser');

INSERT INTO obras(nombre,ubicacion,fecha_inicio,fecha_fin)
VALUES

('Deposito Central','Av. Siempre Viva 123',NULL,NULL),

('Obra Hospital','Buenos Aires','2026-01-10',NULL),

('Obra Escuela','Rosario','2026-03-05',NULL),

('Taller','Deposito Central',NULL,NULL);

INSERT INTO herramientas(
    tipos_herramientas_id,
    marca_id,
    modelo,
    serie,
    fecha_compra,
    valor,
    estados_id,
    obras_id,
    comentarios
)
VALUES
(1, 1, 'GSB13RE', 'TAL-001', '2025-01-15', 180000, 2, 2, ''),
(1, 2, 'HP1630', 'TAL-002', '2025-02-10', 195000, 1, 1, ''),
(2, 1, 'GWS850', 'AMO-001', '2025-01-20', 155000, 2, 3, ''),
(2, 3, 'DWE402', 'AMO-002', '2025-04-15', 170000, 4, 4, 'Esperando reparación'),
(3, 2, 'HR2470', 'ROT-001', '2025-03-01', 350000, 2, 2, ''),
(4, 4, 'MIG250', 'SOL-001', '2025-02-15', 420000, 1, 1, ''),
(5, 5, '6m', 'ESC-001', '2024-12-01', 90000, 2, 3, ''),
(6, 1, 'GLL3', 'LAS-001', '2025-05-20', 285000, 5, NULL, 'Extraviado'),

(1, 3, 'GSB16RE', 'TAL-003', '2025-03-12', 210000, 2, 2, ''),
(1, 1, 'GBM13RE', 'TAL-004', '2025-04-05', 175000, 1, 1, ''),
(1, 2, 'HP1640', 'TAL-005', '2025-05-18', 220000, 2, 3, ''),
(1, 4, 'DW505', 'TAL-006', '2025-06-10', 245000, 1, 4, ''),
(1, 5, 'PDH26', 'TAL-007', '2025-07-02', 230000, 2, 2, ''),
(1, 1, 'GSB550', 'TAL-008', '2025-07-20', 160000, 3, 1, 'En revisión técnica'),
(1, 3, 'DWD014', 'TAL-009', '2025-08-15', 260000, 2, 3, ''),

(2, 1, 'GWS750', 'AMO-003', '2025-02-25', 145000, 1, 1, ''),
(2, 2, 'GWS9-125', 'AMO-004', '2025-03-18', 185000, 2, 2, ''),
(2, 4, 'DWE4120', 'AMO-005', '2025-05-01', 210000, 2, 4, ''),
(2, 5, 'AG125', 'AMO-006', '2025-06-22', 135000, 1, 3, ''),
(2, 3, 'DWE4214', 'AMO-007', '2025-07-11', 225000, 3, 2, 'En mantenimiento'),
(2, 1, 'GWS700', 'AMO-008', '2025-08-03', 150000, 2, 1, ''),
(2, 2, 'GWS1400', 'AMO-009', '2025-08-25', 280000, 4, 3, 'Disco dañado'),

(3, 1, 'GBH2-24', 'ROT-002', '2025-01-30', 320000, 1, 1, ''),
(3, 3, 'D25133K', 'ROT-003', '2025-02-22', 380000, 2, 2, ''),
(3, 2, 'HR2630', 'ROT-004', '2025-04-12', 410000, 2, 4, ''),
(3, 4, 'D25143K', 'ROT-005', '2025-05-08', 395000, 1, 3, ''),
(3, 5, 'RH850', 'ROT-006', '2025-06-14', 290000, 2, 2, ''),
(3, 1, 'GBH18V', 'ROT-007', '2025-07-25', 450000, 3, 1, 'Requiere mantenimiento'),
(3, 3, 'DCH273', 'ROT-008', '2025-08-18', 480000, 2, 4, ''),

(4, 1, 'MIG200', 'SOL-002', '2025-01-18', 390000, 1, 1, ''),
(4, 2, 'MIG180', 'SOL-003', '2025-03-05', 350000, 2, 2, ''),
(4, 3, 'MIG200S', 'SOL-004', '2025-04-20', 410000, 2, 3, ''),
(4, 4, 'MIG250A', 'SOL-005', '2025-05-15', 460000, 1, 4, ''),
(4, 5, 'MIG220', 'SOL-006', '2025-06-30', 430000, 3, 2, 'En mantenimiento'),
(4, 1, 'MIG210', 'SOL-007', '2025-07-18', 415000, 2, 1, ''),
(4, 3, 'MIG300', 'SOL-008', '2025-08-10', 520000, 4, 3, 'Falla en alimentación'),

(5, 1, '5m', 'ESC-002', '2024-11-15', 75000, 1, 1, ''),
(5, 2, '7m', 'ESC-003', '2025-01-10', 110000, 2, 2, ''),
(5, 3, '6m', 'ESC-004', '2025-02-28', 95000, 2, 3, ''),
(5, 4, '8m', 'ESC-005', '2025-04-08', 140000, 1, 4, ''),
(5, 5, '4m', 'ESC-006', '2025-05-25', 65000, 2, 1, ''),
(5, 1, '10m', 'ESC-007', '2025-06-18', 175000, 3, 2, 'Revisión de estructura'),
(5, 2, '6m', 'ESC-008', '2025-07-30', 100000, 2, 4, ''),

(6, 1, 'GLL2', 'LAS-002', '2025-01-25', 230000, 1, 1, ''),
(6, 2, 'GLL3-80', 'LAS-003', '2025-03-15', 310000, 2, 2, ''),
(6, 3, 'DW088K', 'LAS-004', '2025-04-25', 275000, 2, 3, ''),
(6, 4, 'DW089K', 'LAS-005', '2025-05-30', 340000, 1, 4, ''),
(6, 5, 'LL3', 'LAS-006', '2025-06-25', 250000, 2, 1, ''),
(6, 1, 'GLL30', 'LAS-007', '2025-07-15', 195000, 3, 2, 'Calibración pendiente'),
(6, 2, 'GLL50', 'LAS-008', '2025-08-05', 360000, 2, 3, '');

INSERT INTO roles (rol)
VALUES
('ESTANDAR'),
('ADMINISTRADOR');

INSERT INTO usuarios (nombre, apellido, telefono, email, password_hash, rol_id)
VALUES
('Tomas', 'Gomez', '+54 9 11 2345-6789', 'tomas.gomez@example.com','HASH_ARGON', 1),
('Juan', 'Perez', '+54 9 11 3456-7890', 'juan.perez@example.com', 'HASH_ARGON', 1),
('Maria', 'Lopez', '+54 9 11 4567-8901', 'maria.lopez@example.com', 'HASH_ARGON', 1),
('Lucia', 'Fernandez', '+54 9 11 5678-9012', 'lucia.fernandez@example.com', 'HASH_ARGON', 1),
('Carlos', 'Rodriguez', '+54 9 11 6789-0123', 'carlos.rodriguez@example.com', 'HASH_ARGON', 1),
('Ana', 'Martinez', '+54 9 11 7890-1234', 'ana.martinez@example.com', 'HASH_ARGON', 1),
('Javier', 'Sanchez', '+54 9 11 8901-2345', 'javier.sanchez@example.com', 'HASH_ARGON', 1),
('Sofia', 'Diaz', '+54 9 11 9012-3456', 'sofia.diaz@example.com', 'HASH_ARGON', 1),
('Martin', 'Ruiz', '+54 9 11 0123-4567', 'martin.ruiz@example.com', 'HASH_ARGON', 1),
('Valentina', 'Torres', '+54 9 11 1234-5678', 'valentina.torres@example.com', 'HASH_ARGON', 1);


INSERT INTO movimientos
(
    herramientas_id,
    fecha,
    ubicacion_origen,
    ubicacion_destino,
    colaborador,
    motivo,
    comentario
)
VALUES
(1, '2026-06-01', 1, 2, 1, 'Entregada', ''),
(2, '2026-06-02', 1, 1, 2, 'Entregada', ''),
(3, '2026-06-05', 1, 3, 2, 'Entregada', ''),
(4, '2026-06-08', 3, 4, 4, 'Recibida', 'Motor quemado'),
(5, '2026-06-10', 1, 2, 1, 'Entregada', ''),
(6, '2026-06-12', 1, 1, 3, 'Entregada', ''),
(7, '2026-06-15', 1, 3, 2, 'Entregada', ''),
(8, '2026-06-18', 3, NULL, 3, 'Cerrado', 'No encontrada'),
(9, '2026-06-20', 1, 2, 4, 'Entregada', ''),
(10, '2026-06-22', 1, 4, 1, 'Entregada', ''),

(11, '2026-06-25', 1, 3, 2, 'Entregada', ''),
(12, '2026-06-27', 3, 1, 3, 'Recibida', 'Finalización de trabajo'),
(13, '2026-06-28', 1, 2, 4, 'Entregada', ''),
(14, '2026-06-30', 2, 4, 1, 'Entregada', 'Traslado a nueva obra'),
(15, '2026-07-01', 1, 3, 2, 'Entregada', ''),
(16, '2026-07-03', 3, 1, 4, 'Recibida', ''),
(17, '2026-07-05', 1, 2, 3, 'Entregada', ''),
(18, '2026-07-07', 2, 3, 1, 'Entregada', ''),
(19, '2026-07-09', 1, 4, 2, 'Entregada', ''),
(20, '2026-07-11', 4, 1, 4, 'Recibida', 'Trabajo terminado'),

(21, '2026-07-13', 1, 2, 1, 'Entregada', ''),
(22, '2026-07-15', 2, 4, 2, 'Entregada', 'Cambio de obra'),
(23, '2026-07-17', 1, 3, 3, 'Entregada', ''),
(24, '2026-07-19', 3, 1, 4, 'Recibida', 'Devolución de herramienta'),
(25, '2026-07-21', 1, 2, 1, 'Entregada', ''),
(26, '2026-07-23', 1, 4, 2, 'Entregada', ''),
(27, '2026-07-25', 4, 1, 3, 'Recibida', 'Finalización de obra'),
(28, '2026-07-27', 1, 3, 4, 'Entregada', ''),
(29, '2026-07-29', 3, 2, 1, 'Entregada', 'Reasignación de obra'),
(30, '2026-07-31', 2, 1, 2, 'Recibida', 'Retorno a depósito'),

(31, '2026-08-02', 1, 4, 3, 'Entregada', ''),
(32, '2026-08-04', 4, 2, 4, 'Entregada', 'Cambio de ubicación'),
(33, '2026-08-06', 1, 3, 1, 'Entregada', ''),
(34, '2026-08-08', 3, 1, 2, 'Recibida', 'Herramienta devuelta'),
(35, '2026-08-10', 1, 2, 3, 'Entregada', ''),
(36, '2026-08-12', 2, 4, 4, 'Entregada', ''),
(37, '2026-08-14', 4, 1, 1, 'Recibida', 'Fin de trabajo'),
(38, '2026-08-16', 1, 3, 2, 'Entregada', ''),
(39, '2026-08-18', 3, 2, 3, 'Entregada', 'Traslado de herramienta'),
(40, '2026-08-20', 2, 1, 4, 'Recibida', 'Regreso al depósito'),

(41, '2026-08-22', 1, 2, 1, 'Entregada', ''),
(42, '2026-08-24', 1, 4, 2, 'Entregada', ''),
(43, '2026-08-26', 4, 3, 3, 'Entregada', 'Cambio de frente de trabajo'),
(44, '2026-08-28', 3, 1, 4, 'Recibida', ''),
(45, '2026-08-30', 1, 2, 1, 'Entregada', ''),
(46, '2026-09-01', 2, 3, 2, 'Entregada', ''),
(47, '2026-09-03', 3, 4, 3, 'Entregada', ''),
(48, '2026-09-05', 4, 1, 4, 'Recibida', 'Herramienta devuelta al depósito'),
(49, '2026-09-07', 1, 3, 1, 'Entregada', ''),
(50, '2026-09-09', 3, NULL, 2, 'Cerrado', 'Herramienta extraviada');


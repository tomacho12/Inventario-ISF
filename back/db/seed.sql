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
    comentarios)
VALUES
(1, 1, 'GSB13RE', 'TAL-001', '2025-01-15', 180000, 2, 2, ''),
(1, 2, 'HP1630',  'TAL-002', '2025-02-10', 195000, 1, 1, ''),
(2, 1, 'GWS850',  'AMO-001', '2025-01-20', 155000, 2, 3, ''),
(2, 3, 'DWE402',  'AMO-002', '2025-04-15', 170000, 4, 4, 'Esperando reparación'),
(3, 2, 'HR2470',  'ROT-001', '2025-03-01', 350000, 2, 2, ''),
(4, 4, 'MIG250',  'SOL-001', '2025-02-15', 420000, 1, 1, ''),
(5, 5, '6m',      'ESC-001', '2024-12-01', 90000, 2, 3, ''),
(6, 1, 'GLL3',    'LAS-001', '2025-05-20', 285000, 5, NULL, 'Extraviado');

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

(1,'2026-06-01',1,2,1,'Entregada',''),

(3,'2026-06-05',1,3,2,'Entregada',''),

(5,'2026-06-10',1,2,1,'Entregada',''),

(4,'2026-06-20',3,4,4,'Recibida','Motor quemado'),

(6,'2026-06-25',2,NULL,3,'Cerrado','No encontrada');



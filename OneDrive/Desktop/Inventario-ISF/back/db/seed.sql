USE inventario;

INSERT INTO estados(estado)
VALUES
('Disponible'),
('En Obra'),
('En Reparacion'),
('Rota'),
('Perdida');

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

INSERT INTO herramientas
(
tipos_herramientas_id,
marca,
modelo,
serie,
fecha_compra,
valor,
estados_id,
obras_id,
comentarios
)

VALUES

(1,'Bosch','GSB13RE','TAL001','2025-01-15',180000,2,2,''),

(1,'Makita','HP1630','TAL002','2025-02-10',195000,1,1,''),

(2,'Bosch','GWS850','AMO001','2025-01-20',155000,2,3,''),

(2,'DeWalt','DWE402','AMO002','2025-04-15',170000,4,4,'Esperando reparación'),

(3,'Makita','HR2470','ROT001','2025-03-01',350000,2,2,''),

(4,'Lusqtoff','MIG250','SOL001','2025-02-15',420000,1,1,''),

(5,'Alumax','6m','ESC001','2024-12-01',90000,2,3,''),

(6,'Bosch','GLL3','LAS001','2025-05-20',285000,5,NULL,'Extraviado');

INSERT INTO movimientos
(
herramientas_id,
fecha,
ubicacion_origen,
ubicacion_destino,
empleado,
motivo,
estado,
comentario
)

VALUES

(1,'2026-06-01 08:30:00',1,2,'Juan Perez','Asignacion','Entregada',''),

(3,'2026-06-05 10:15:00',1,3,'Carlos Gomez','Asignacion','Entregada',''),

(5,'2026-06-10 09:00:00',1,2,'Juan Perez','Asignacion','Entregada',''),

(4,'2026-06-20 16:00:00',3,4,'Miguel Diaz','Rotura','Recibida','Motor quemado'),

(8,'2026-06-25 18:30:00',2,NULL,'Pedro Ruiz','Perdida','Cerrado','No encontrada');
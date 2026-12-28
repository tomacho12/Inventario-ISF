-- Corrige acentos en una base ya cargada
SET NAMES utf8mb4;

UPDATE estados SET estado = 'En Reparación' WHERE estado = 'En Reparacion';
UPDATE tipos_herramientas SET tipos = 'Nivel Láser' WHERE tipos = 'Nivel Laser';
UPDATE tipos_herramientas SET tipos = 'Atornillador Eléctrico' WHERE tipos = 'Atornillador Electrico';
UPDATE tipos_herramientas SET tipos = 'Cortadora de Cerámica' WHERE tipos = 'Cortadora de Ceramica';
UPDATE tipos_herramientas SET tipos = 'Cortadora de Hormigón' WHERE tipos = 'Cortadora de Hormigon';
UPDATE tipos_herramientas SET tipos = 'Multímetro' WHERE tipos = 'Multimetro';
UPDATE tipos_herramientas SET tipos = 'Detector de Tensión' WHERE tipos = 'Detector de Tension';
UPDATE tipos_herramientas SET tipos = 'Medidor Láser' WHERE tipos = 'Medidor Laser';
UPDATE tipos_herramientas SET tipos = 'Gato Hidráulico' WHERE tipos = 'Gato Hidraulico';
UPDATE tipos_herramientas SET tipos = 'Prensa Hidráulica' WHERE tipos = 'Prensa Hidraulica';
UPDATE tipos_herramientas SET tipos = 'Hidráulica Manual' WHERE tipos = 'Hidraulica Manual';
UPDATE tipos_herramientas SET tipos = 'Llave Neumática' WHERE tipos = 'Llave Neumatica';
UPDATE obras SET nombre = REPLACE(nombre, 'Deposito', 'Depósito');
UPDATE usuarios SET nombre = 'Tomás' WHERE BINARY nombre = 'Tomas';
UPDATE usuarios SET nombre = 'María' WHERE BINARY nombre = 'Maria';
UPDATE usuarios SET nombre = 'Lucía' WHERE BINARY nombre = 'Lucia';
UPDATE usuarios SET nombre = 'Sofía' WHERE BINARY nombre = 'Sofia';
UPDATE usuarios SET nombre = 'Martín' WHERE BINARY nombre = 'Martin';
UPDATE usuarios SET apellido = 'Gómez' WHERE BINARY apellido = 'Gomez';
UPDATE usuarios SET apellido = 'Pérez' WHERE BINARY apellido = 'Perez';
UPDATE usuarios SET apellido = 'López' WHERE BINARY apellido = 'Lopez';
UPDATE usuarios SET apellido = 'Fernández' WHERE BINARY apellido = 'Fernandez';
UPDATE usuarios SET apellido = 'Rodríguez' WHERE BINARY apellido = 'Rodriguez';
UPDATE usuarios SET apellido = 'Martínez' WHERE BINARY apellido = 'Martinez';
UPDATE usuarios SET apellido = 'Sánchez' WHERE BINARY apellido = 'Sanchez';
UPDATE usuarios SET apellido = 'Díaz' WHERE BINARY apellido = 'Diaz';

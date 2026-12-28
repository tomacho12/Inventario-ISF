-- El archivo está en UTF-8: sin esto, la consola de Windows rompe los acentos
SET NAMES utf8mb4;

DROP DATABASE IF EXISTS inventario;

CREATE DATABASE inventario
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE inventario;


CREATE TABLE nodos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(45) NOT NULL UNIQUE,
    ubicacion VARCHAR(100),
    activo BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE TABLE roles (
    id INT AUTO_INCREMENT PRIMARY KEY,
    rol VARCHAR(25) NOT NULL UNIQUE
);

CREATE TABLE estados (
    id INT AUTO_INCREMENT PRIMARY KEY,
    estado VARCHAR(45) NOT NULL UNIQUE
);

CREATE TABLE tipos_herramientas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    tipos VARCHAR(45) NOT NULL UNIQUE
);

CREATE TABLE marca (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(45) NOT NULL UNIQUE
);

CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(45) NOT NULL,
    apellido VARCHAR(45) NOT NULL,
    telefono VARCHAR(20),
    email VARCHAR(100) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    rol_id INT NOT NULL,
    nodo_id INT NOT NULL,
    activo BOOLEAN NOT NULL DEFAULT TRUE,

    FOREIGN KEY (rol_id)
        REFERENCES roles(id),

    FOREIGN KEY (nodo_id)
        REFERENCES nodos(id)
);

CREATE TABLE obras (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(45) NOT NULL,
    ubicacion VARCHAR(100),
    fecha_inicio DATE,
    fecha_fin DATE,
    nodo_id INT NOT NULL,

    FOREIGN KEY (nodo_id)
        REFERENCES nodos(id)
);

CREATE TABLE herramientas (

    id INT AUTO_INCREMENT PRIMARY KEY,
    tipos_herramientas_id INT NOT NULL,
    marca_id INT NOT NULL,
    modelo VARCHAR(45),
    serie VARCHAR(45) UNIQUE,
    fecha_compra DATE,
    valor DECIMAL(10,2),
    estados_id INT,
    obras_id INT,
    nodo_id INT NOT NULL,
    comentarios TEXT,
    -- Se graba en la herramienta: no debe cambiar nunca
    codigo VARCHAR(20) NOT NULL UNIQUE DEFAULT (CONCAT('ISF-H-', HEX(RANDOM_BYTES(4)))),

    FOREIGN KEY (tipos_herramientas_id)
        REFERENCES tipos_herramientas(id),

    FOREIGN KEY (marca_id)
        REFERENCES marca(id),

    FOREIGN KEY (estados_id)
        REFERENCES estados(id),

    FOREIGN KEY (obras_id)
        REFERENCES obras(id),

    FOREIGN KEY (nodo_id)
        REFERENCES nodos(id)
);

-- Un movimiento es un traslado: fecha, origen, destino, quien lo hizo y por que.
-- Lo que viaja en el esta en movimientos_herramientas y movimientos_consumibles.
--
-- Segun el motivo:
--   Ingreso  (alta de herramienta o consumible): sin origen, con destino
--   Baja     (perdida, robo, rotura o consumo): con origen, sin destino
--   el resto (Traslado, Asignacion, Devolucion...): con origen y destino
CREATE TABLE movimientos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    fecha DATE NOT NULL,
    ubicacion_origen INT,       -- NULL solo en un ingreso
    ubicacion_destino INT,      -- NULL solo en una baja
    colaborador INT,
    nodo_id INT,
    motivo VARCHAR(100),
    comentario TEXT,
    estado_baja_id INT,         -- en una baja de herramientas: Perdida, Robada o Rota

    CHECK (ubicacion_origen IS NOT NULL OR ubicacion_destino IS NOT NULL),

    -- El listado filtra por nodo y ordena por fecha; el resumen filtra por nodo y mes
    INDEX idx_movimientos_nodo_fecha (nodo_id, fecha),

    FOREIGN KEY (estado_baja_id)
        REFERENCES estados(id),

    FOREIGN KEY (ubicacion_origen)
        REFERENCES obras(id),

    FOREIGN KEY (ubicacion_destino)
        REFERENCES obras(id),

    FOREIGN KEY (colaborador)
        REFERENCES usuarios(id),

    FOREIGN KEY (nodo_id)
        REFERENCES nodos(id)
);

-- Herramientas que viajaron en cada movimiento (una fila por herramienta)
CREATE TABLE movimientos_herramientas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    movimiento_id INT NOT NULL,
    herramienta_id INT NOT NULL,

    UNIQUE (movimiento_id, herramienta_id),

    FOREIGN KEY (movimiento_id)
        REFERENCES movimientos(id)
        ON DELETE CASCADE,

    FOREIGN KEY (herramienta_id)
        REFERENCES herramientas(id)
);

CREATE TABLE tipos_consumibles (
    id INT AUTO_INCREMENT PRIMARY KEY,
    tipo VARCHAR(45) NOT NULL UNIQUE,
    -- TRUE si es un elemento de proteccion personal (EPP): sus consumibles
    -- llevan fila en elementos_proteccion y pueden tener talle.
    es_proteccion BOOLEAN NOT NULL DEFAULT FALSE
);

CREATE TABLE consumibles (
    id INT AUTO_INCREMENT PRIMARY KEY,
    tipos_consumibles_id INT NOT NULL,
    marca_id INT,
    nombre VARCHAR(100) NOT NULL,
    modelo VARCHAR(45),
    cantidad INT NOT NULL DEFAULT 0,
    unidad_medida VARCHAR(20),
    obras_id INT,
    nodo_id INT NOT NULL,
    comentarios TEXT,
    -- Uno por articulo: lo comparten sus filas de stock en distintas obras
    codigo VARCHAR(20) NOT NULL DEFAULT (CONCAT('ISF-C-', HEX(RANDOM_BYTES(4)))),

    INDEX idx_consumibles_codigo (codigo),

    FOREIGN KEY (tipos_consumibles_id)
        REFERENCES tipos_consumibles(id),

    FOREIGN KEY (marca_id)
        REFERENCES marca(id),

    FOREIGN KEY (obras_id)
        REFERENCES obras(id),

    FOREIGN KEY (nodo_id)
        REFERENCES nodos(id)
);


-- Subtipo de consumibles: elementos de proteccion personal (botas, cascos, guantes...).
-- Cada fila extiende un consumible con los datos propios del EPP.
CREATE TABLE elementos_proteccion (
    consumible_id INT PRIMARY KEY,
    talle VARCHAR(10),

    FOREIGN KEY (consumible_id)
        REFERENCES consumibles(id)
        ON DELETE CASCADE
);


-- Consumibles que viajaron en cada movimiento, con la cantidad.
-- consumible_id es la fila de stock del origen de la que salieron.
CREATE TABLE movimientos_consumibles (
    id INT AUTO_INCREMENT PRIMARY KEY,
    movimiento_id INT NOT NULL,
    consumible_id INT NOT NULL,
    cantidad INT NOT NULL CHECK (cantidad > 0),

    UNIQUE (movimiento_id, consumible_id),

    FOREIGN KEY (movimiento_id)
        REFERENCES movimientos(id)
        ON DELETE CASCADE,

    FOREIGN KEY (consumible_id)
        REFERENCES consumibles(id)
);

-- Precios de consumibles y registro de roturas por movimiento
ALTER TABLE consumibles ADD COLUMN precio DECIMAL(10,2);
ALTER TABLE movimientos_consumibles ADD COLUMN precio_unitario DECIMAL(10,2);
ALTER TABLE movimientos_herramientas ADD COLUMN rota BOOLEAN NOT NULL DEFAULT FALSE;

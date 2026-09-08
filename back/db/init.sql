DROP DATABASE IF EXISTS inventario;

CREATE DATABASE inventario
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE inventario;

CREATE TABLE estados(
    id INT AUTO_INCREMENT PRIMARY KEY,
    estado VARCHAR(45) NOT NULL
);

CREATE TABLE tipos_herramientas(
    id INT AUTO_INCREMENT PRIMARY KEY,
    tipos VARCHAR(45) NOT NULL
);

CREATE TABLE roles (
    id INT AUTO_INCREMENT PRIMARY KEY,
    rol VARCHAR(25) NOT NULL UNIQUE
);

CREATE TABLE marca(
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(45) NOT NULL
);

CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(45) NOT NULL,
    apellido VARCHAR(45) NOT NULL,
    telefono VARCHAR(20),
    email VARCHAR(100) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    rol_id INT NOT NULL, 
    activo BOOLEAN NOT NULL DEFAULT TRUE,
    FOREIGN KEY(rol_id) REFERENCES roles(id)
);

CREATE TABLE obras(
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(45) NOT NULL,
    ubicacion VARCHAR(100),
    fecha_inicio DATE,
    fecha_fin DATE
);

CREATE TABLE herramientas(

    id INT AUTO_INCREMENT PRIMARY KEY,
    tipos_herramientas_id INT NOT NULL,
    marca_id INT NOT NULL,
    modelo VARCHAR(45),
    serie VARCHAR(45) UNIQUE,
    fecha_compra DATE,
    valor DECIMAL(10,2),
    estados_id INT,
    obras_id INT,
    comentarios TEXT,
    FOREIGN KEY (tipos_herramientas_id)
        REFERENCES tipos_herramientas(id),
    FOREIGN KEY (estados_id)
        REFERENCES estados(id),
    FOREIGN KEY (obras_id)
        REFERENCES obras(id),
    FOREIGN KEY (marca_id)
        REFERENCES marca(id)
);

CREATE TABLE movimientos(

    id INT AUTO_INCREMENT PRIMARY KEY,
    herramientas_id INT NOT NULL,
    fecha DATE NOT NULL,
    ubicacion_origen  INT,
    ubicacion_destino INT,
    colaborador int,
    motivo VARCHAR(100),
    comentario TEXT,

    FOREIGN KEY (herramientas_id)
        REFERENCES herramientas(id),
    FOREIGN KEY (ubicacion_origen)
        REFERENCES obras(id),
    FOREIGN KEY (ubicacion_destino)
        REFERENCES obras(id),
    FOREIGN KEY (colaborador)
        REFERENCES usuarios(id)
);
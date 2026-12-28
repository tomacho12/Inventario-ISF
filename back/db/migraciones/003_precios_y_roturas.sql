-- Precios de consumibles y registro de roturas por movimiento
ALTER TABLE consumibles ADD COLUMN precio DECIMAL(10,2);
ALTER TABLE movimientos_consumibles ADD COLUMN precio_unitario DECIMAL(10,2);
ALTER TABLE movimientos_herramientas ADD COLUMN rota BOOLEAN NOT NULL DEFAULT FALSE;

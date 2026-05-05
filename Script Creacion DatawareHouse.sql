-- -----------------------------------------------------
-- Script de Creación de Tablas para Data Warehouse
-- Base de Datos: MySQL
-- Esquema: Estrella (basado en la imagen)
-- -----------------------------------------------------

-- Deshabilitar chequeo de claves foráneas temporalmente para crear las tablas
SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0;

-- -----------------------------------------------------
-- Tabla de Dimensión: DimPais
-- -----------------------------------------------------
Create database DataWareHouseBDA;
use DataWareHouseBDA;
DROP TABLE IF EXISTS Pais;

CREATE TABLE IF NOT EXISTS `d_Pais` (
  `id_pais` INT NOT NULL AUTO_INCREMENT,
  `nombre_pais` VARCHAR(100) NOT NULL,
  PRIMARY KEY (`id_pais`)
) ENGINE = InnoDB
DEFAULT CHARACTER SET = utf8mb4;


-- -----------------------------------------------------
-- Tabla de Dimensión: DimProducto
-- -----------------------------------------------------
DROP TABLE IF EXISTS `d_Producto`;

CREATE TABLE IF NOT EXISTS `d_Producto` (
  `id_producto` INT NOT NULL AUTO_INCREMENT,
  `nombre_producto` VARCHAR(255) NOT NULL,
  `categoria_producto` VARCHAR(100) NULL,
  PRIMARY KEY (`id_producto`)
) ENGINE = InnoDB
DEFAULT CHARACTER SET = utf8mb4;


-- -----------------------------------------------------
-- Tabla de Dimensión: DimFecha
-- -----------------------------------------------------
DROP TABLE IF EXISTS `d_Fecha`;

CREATE TABLE IF NOT EXISTS `d_Fecha` (
  `id_fecha` INT NOT NULL AUTO_INCREMENT,
  `fecha` DATE NOT NULL,
  -- En un DWH real, esta tabla suele tener más columnas:
  -- anio, mes, nombre_mes, dia, dia_semana, trimestre, etc.
  PRIMARY KEY (`id_fecha`),
  UNIQUE INDEX `fecha_UNIQUE` (`fecha` ASC) VISIBLE
) ENGINE = InnoDB
DEFAULT CHARACTER SET = utf8mb4;


-- -----------------------------------------------------
-- Tabla de Dimensión: DimGrupoEtario
-- -----------------------------------------------------
DROP TABLE IF EXISTS `GrupoEtario`;

CREATE TABLE IF NOT EXISTS `d_GrupoEtario` (
  `id_grupo_etario` INT NOT NULL AUTO_INCREMENT,
  `nombre_grupo_etario` VARCHAR(100) NOT NULL,
  PRIMARY KEY (`id_grupo_etario`)
) ENGINE = InnoDB
DEFAULT CHARACTER SET = utf8mb4;


-- -----------------------------------------------------
-- Tabla de Dimensión: DimGenero
-- -----------------------------------------------------
DROP TABLE IF EXISTS `d_Genero`;

CREATE TABLE IF NOT EXISTS `d_Genero` (
  `id_genero` INT NOT NULL AUTO_INCREMENT,
  `genero` VARCHAR(50) NOT NULL,
  PRIMARY KEY (`id_genero`)
) ENGINE = InnoDB
DEFAULT CHARACTER SET = utf8mb4;


-- -----------------------------------------------------
-- Tabla de Hechos: FactVentas
-- -----------------------------------------------------
DROP TABLE IF EXISTS `f_Ventas`;

CREATE TABLE IF NOT EXISTS `f_Ventas` (
  -- Claves Foráneas de las Dimensiones
  `id_pais` INT NOT NULL,
  `id_producto` INT NOT NULL,
  `id_fecha` INT NOT NULL,
  `id_grupo_etario` INT NOT NULL,
  `id_genero` INT NOT NULL,
  
  -- Métricas (Measures)
  `ganancia_total` DECIMAL(12, 2) NOT NULL DEFAULT 0.00,
  `cantidad_productos_vendidos` INT NOT NULL DEFAULT 0,

  -- Definición de Restricciones de Clave Foránea
  CONSTRAINT `fk_ventas_pais`
    FOREIGN KEY (`id_pais`)
    REFERENCES `d_Pais` (`id_pais`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION,
    
  CONSTRAINT `fk_ventas_producto`
    FOREIGN KEY (`id_producto`)
    REFERENCES `d_Producto` (`id_producto`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION,
    
  CONSTRAINT `fk_ventas_fecha`
    FOREIGN KEY (`id_fecha`)
    REFERENCES `d_Fecha` (`id_fecha`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION,
    
  CONSTRAINT `fk_ventas_grupo_etario`
    FOREIGN KEY (`id_grupo_etario`)
    REFERENCES `d_GrupoEtario` (`id_grupo_etario`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION,
    
  CONSTRAINT `fk_ventas_genero`
    FOREIGN KEY (`id_genero`)
    REFERENCES `d_Genero` (`id_genero`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION
) ENGINE = InnoDB
DEFAULT CHARACTER SET = utf8mb4;

-- Restaurar el chequeo de claves foráneas
SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS;
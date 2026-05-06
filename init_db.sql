-- Script de inicialización de la base de datos
CREATE DATABASE IF NOT EXISTS productos_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE productos_db;

-- La tabla se crea automáticamente con SQLAlchemy al iniciar la app.
-- Este script solo asegura que la BD exista.

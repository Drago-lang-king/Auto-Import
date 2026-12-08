-- phpMyAdmin SQL Dump
-- version 5.2.3
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 08-12-2026 a las 18:37:12
-- Versión del servidor: 10.11.19-MariaDB
-- Versión de PHP: 8.5.13

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `importadora_vehiculos`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `alembic_version`
--

CREATE TABLE `alembic_version` (
  `version_num` varchar(32) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `alembic_version`
--

INSERT INTO `alembic_version` (`version_num`) VALUES
('c989dc843a84');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `clientes`
--

CREATE TABLE `clientes` (
  `id_cliente` int(11) NOT NULL,
  `nombre` varchar(50) NOT NULL,
  `apellido` varchar(50) NOT NULL,
  `ci` varchar(20) NOT NULL,
  `telefono` varchar(15) DEFAULT NULL,
  `correo` varchar(100) DEFAULT NULL,
  `direccion` varchar(100) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `clientes`
--

INSERT INTO `clientes` (`id_cliente`, `nombre`, `apellido`, `ci`, `telefono`, `correo`, `direccion`) VALUES
(1, 'Julian', 'Quispe Aroma', '323222', '7541521', 'juliafffn@gmail.com', 'av. Brazil'),
(3, 'Maria', 'Lopez', '87654321', '70111222', 'maria@gmail.com', 'El Alto'),
(4, 'Carlos', 'Mamani', '45678912', '72223344', 'carlos@gmail.com', 'La Paz'),
(5, 'Ana', 'Quispe', '98765432', '73334455', 'ana@gmail.com', 'Achocalla'),
(6, 'Adrian', 'Laura Mendoza', '8732924', '7584102', 'Adrian@gmail.com', 'Calle. ituralde'),
(7, 'Luis', 'Mamani Quispe', '65432101', '70123401', 'luis.mamani@example.com', 'Zona Villa Fátima, La Paz'),
(8, 'María', 'Fernández Rojas', '65432102', '70123402', 'maria.fernandez@example.com', 'Zona Sopocachi, La Paz'),
(9, 'Carlos', 'Gutiérrez Flores', '65432103', '70123403', 'carlos.gutierrez@example.com', 'Zona Miraflores, La Paz'),
(10, 'Ana', 'Quispe Condori', '65432104', '70123404', 'ana.quispe@example.com', 'Zona Calacoto, La Paz'),
(11, 'Jorge', 'Mendoza Vargas', '65432105', '70123405', 'jorge.mendoza@example.com', 'Zona Obrajes, La Paz'),
(12, 'Lucía', 'Pérez Salazar', '65432106', '70123406', 'lucia.perez@example.com', 'Zona Achumani, La Paz'),
(13, 'Roberto', 'Flores Mamani', '65432107', '70123407', 'roberto.flores@example.com', 'Zona San Pedro, La Paz'),
(14, 'Daniela', 'Rojas López', '65432108', '70123408', 'daniela.rojas@example.com', 'Zona Centro, La Paz'),
(15, 'Miguel', 'Torrez Choque', '65432109', '70123409', 'miguel.torrez@example.com', 'Villa Adela, El Alto'),
(16, 'Paola', 'Rivera Gómez', '65432110', '70123410', 'paola.rivera@example.com', 'Ciudad Satélite, El Alto'),
(17, 'Fernando', 'Castro Vega', '65432111', '70123411', 'fernando.castro@example.com', 'Zona Río Seco, El Alto'),
(18, 'Gabriela', 'Navarro Lima', '65432112', '70123412', 'gabriela.navarro@example.com', 'Zona Sopocachi, La Paz'),
(19, 'Andrés', 'Paredes Cruz', '65432113', '70123413', 'andres.paredes@example.com', 'Zona Miraflores, La Paz'),
(20, 'Valeria', 'Ortiz Ramos', '65432114', '70123414', 'valeria.ortiz@example.com', 'Zona Calacoto, La Paz'),
(21, 'Ricardo', 'Calle Mendoza', '65432115', '70123415', 'ricardo.calle@example.com', 'Villa Dolores, El Alto'),
(22, 'Natalia', 'Suárez Gómez', '65432116', '70123416', 'natalia.suarez@example.com', 'Zona Obrajes, La Paz'),
(23, 'Pablo', 'Villarroel Soto', '65432117', '70123417', 'pablo.villarroel@example.com', 'Zona Achumani, La Paz'),
(24, 'Andrea', 'López Mamani', '65432118', '70123418', 'andrea.lopez@example.com', 'Zona Tembladerani, La Paz'),
(25, 'Eduardo', 'Cárdenas Rojas', '65432119', '70123419', 'eduardo.cardenas@example.com', 'Zona 16 de Julio, El Alto'),
(26, 'Carolina', 'Flores Gutiérrez', '65432120', '70123420', 'carolina.flores@example.com', 'Zona Centro, La Paz'),
(27, 'Diego', 'Salazar Méndez', '65432121', '70123421', 'diego.salazar@example.com', 'Zona Sopocachi, La Paz'),
(28, 'Verónica', 'Choque Mamani', '65432122', '70123422', 'veronica.choque@example.com', 'Zona Villa Copacabana, La Paz'),
(29, 'Óscar', 'Ramos Fernández', '65432123', '70123423', 'oscar.ramos@example.com', 'Zona Los Andes, El Alto'),
(30, 'Patricia', 'Vargas Pérez', '65432124', '70123424', 'patricia.vargas@example.com', 'Zona San Miguel, La Paz'),
(31, 'Sergio', 'Molina Quispe', '65432125', '70123425', 'sergio.molina@example.com', 'Zona Ciudad Satélite, El Alto'),
(32, 'Camila', 'Aguilar Torres', '65432126', '70123426', 'camila.aguilar@example.com', 'Zona Calacoto, La Paz'),
(33, 'Raúl', 'Méndez Flores', '65432127', '70123427', 'raul.mendez@example.com', 'Zona Miraflores, La Paz'),
(34, 'Silvia', 'Condori Rojas', '65432128', '70123428', 'silvia.condori@example.com', 'Zona Villa Fátima, La Paz'),
(35, 'Martín', 'Gómez Rivera', '65432129', '70123429', 'martin.gomez@example.com', 'Zona Obrajes, La Paz'),
(36, 'Elena', 'Soto Mendoza', '65432130', '70123430', 'elena.soto@example.com', 'Zona Achumani, La Paz');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `detalle_venta`
--

CREATE TABLE `detalle_venta` (
  `id_detalle` int(11) NOT NULL,
  `id_venta` int(11) NOT NULL,
  `id_vehiculo` int(11) NOT NULL,
  `precio_venta` decimal(12,2) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `detalle_venta`
--

INSERT INTO `detalle_venta` (`id_detalle`, `id_venta`, `id_vehiculo`, `precio_venta`) VALUES
(1, 1, 1, 95000.00),
(2, 2, 2, 660000.00),
(3, 3, 3, 500000.00),
(7, 5, 8, 17500.00),
(8, 6, 4, 45354343.00),
(9, 7, 45, 82000.00),
(10, 7, 47, 90000.00),
(11, 8, 23, 113000.00),
(12, 8, 53, 215000.00);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `empleados`
--

CREATE TABLE `empleados` (
  `id_empleado` int(11) NOT NULL,
  `nombre` varchar(50) NOT NULL,
  `apellido_paterno` varchar(50) NOT NULL,
  `apellido_materno` varchar(50) NOT NULL,
  `ci` varchar(20) NOT NULL,
  `telefono` varchar(15) DEFAULT NULL,
  `direccion` varchar(100) DEFAULT NULL,
  `cargo` varchar(50) NOT NULL,
  `email` varchar(100) NOT NULL,
  `foto` varchar(255) DEFAULT NULL,
  `fecha_nacimiento` date DEFAULT NULL,
  `fecha_contratacion` date DEFAULT NULL,
  `area_trabajo` varchar(50) NOT NULL,
  `estado` varchar(20) NOT NULL,
  `observaciones` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `empleados`
--

INSERT INTO `empleados` (`id_empleado`, `nombre`, `apellido_paterno`, `apellido_materno`, `ci`, `telefono`, `direccion`, `cargo`, `email`, `foto`, `fecha_nacimiento`, `fecha_contratacion`, `area_trabajo`, `estado`, `observaciones`) VALUES
(1, 'Jose ', 'Apaza', 'Perez', '332322', '77755532', 'av. litoral / c. Tarija', 'empleado', 'joseapaza@gmail.com', 'uploads/empleados/2ad9a627cc83469b92639a90a1dfd6bd_foto.jpg', NULL, '2026-06-16', 'Ventas', 'Inactivo', ''),
(2, 'Alan Fernando', 'Paco', 'Suri', '4332456', '78465415', '', 'vendedor', 'alanfernandopaco@gmail.com', 'uploads/empleados/edaca9f4fd764b829349c5c44fcc240b_laptop.jpg', '2003-06-06', '2024-02-17', 'Logística', 'Activo', ''),
(3, 'Gonzalo ', 'Ramos', 'Amaru', '8844411', '43523232', 'av. Bautista Sabedra', 'Administrador', 'gonzaloramosamaru@gamil.com', 'uploads/empleados/0207824dcca845a2a783bc525bbecc52_fondo.webp', '2001-02-23', '2020-02-04', 'Mecánica', 'Activo', ''),
(4, 'Sara', 'Flores', 'Conde', '433355', '', 'zona Franca', 'empleado', 'sara@gmail.com', 'uploads/empleados/613722a0687a4e5a8e58497d77261e9a_sara.webp', '2000-01-05', '2026-08-20', 'Ventas', 'Activo', ''),
(5, 'Roman', 'Sandoval ', 'Llagua', '8729273', '72629287', 'Zona alto lima ', 'Ventas', 'roman@gmail.com', 'uploads/empleados/00a807dbe1104e80bf478e250a454243_16907.png', '2002-11-10', '2026-11-02', 'Ventas', 'Activo', ''),
(6, 'Carlos', 'Mendoza', 'Flores', '7854101', '71234501', 'Zona Sopocachi, La Paz', 'Vendedor', 'carlos.mendoza@example.com', NULL, '1995-04-12', '2025-01-10', 'Ventas', 'Activo', 'Buen desempeño'),
(7, 'María', 'Fernández', 'Rojas', '7854102', '71234502', 'Zona Miraflores, La Paz', 'Administradora', 'maria.fernandez@example.com', NULL, '1990-08-21', '2024-03-15', 'Administración', 'Activo', 'Responsable del área'),
(8, 'Jorge', 'Quispe', 'Mamani', '7854103', '71234503', 'Zona Villa Fátima, La Paz', 'Vendedor', 'jorge.quispe@example.com', NULL, '1998-02-18', '2025-02-01', 'Ventas', 'Activo', 'Buen trato al cliente'),
(9, 'Ana', 'Gutiérrez', 'López', '7854104', '71234504', 'Zona Calacoto, La Paz', 'Contadora', 'ana.gutierrez@example.com', NULL, '1992-11-05', '2024-06-10', 'Contabilidad', 'Activo', 'Encargada de registros'),
(10, 'Roberto', 'Salazar', 'Cruz', '7854105', '71234505', 'Zona Achumani, La Paz', 'Mecánico', 'roberto.salazar@example.com', NULL, '1988-06-14', '2023-08-20', 'Mantenimiento', 'Activo', 'Experiencia técnica'),
(11, 'Lucía', 'Vargas', 'Pérez', '7854106', '71234506', 'Zona Obrajes, La Paz', 'Secretaria', 'lucia.vargas@example.com', NULL, '1996-09-23', '2025-03-01', 'Administración', 'Activo', 'Apoyo administrativo'),
(12, 'Miguel', 'Torrez', 'Choque', '7854107', '71234507', 'Zona Villa Copacabana, La Paz', 'Vendedor', 'miguel.torrez@example.com', NULL, '1994-01-30', '2024-09-12', 'Ventas', 'Activo', 'Atención comercial'),
(13, 'Daniela', 'Rojas', 'Mamani', '7854108', '71234508', 'Zona Centro, La Paz', 'Recepcionista', 'daniela.rojas@example.com', NULL, '1999-07-16', '2025-04-05', 'Administración', 'Activo', 'Atención al público'),
(14, 'Fernando', 'Castro', 'Vega', '7854109', '71234509', 'Zona San Pedro, La Paz', 'Chofer', 'fernando.castro@example.com', NULL, '1987-12-08', '2023-11-01', 'Logística', 'Activo', 'Responsable de traslados'),
(15, 'Paola', 'Rivera', 'Condori', '7854110', '71234510', 'Zona Tembladerani, La Paz', 'Vendedora', 'paola.rivera@example.com', NULL, '1997-03-25', '2025-05-15', 'Ventas', 'Activo', 'Buen desempeño'),
(16, 'Andrés', 'Mamani', 'Quispe', '7854111', '71234511', 'Zona Villa Adela, El Alto', 'Mecánico', 'andres.mamani@example.com', NULL, '1991-05-19', '2024-02-10', 'Mantenimiento', 'Activo', 'Revisión de vehículos'),
(17, 'Carla', 'Suárez', 'Gómez', '7854112', '71234512', 'Zona Ciudad Satélite, El Alto', 'Contadora', 'carla.suarez@example.com', NULL, '1993-10-11', '2024-07-01', 'Contabilidad', 'Activo', 'Control financiero'),
(18, 'Diego', 'Paredes', 'Flores', '7854113', '71234513', 'Zona Río Seco, El Alto', 'Vendedor', 'diego.paredes@example.com', NULL, '1996-12-17', '2025-06-01', 'Ventas', 'Activo', 'Atención comercial'),
(19, 'Valeria', 'Ortiz', 'Ramos', '7854114', '71234514', 'Zona Sopocachi, La Paz', 'Asistente administrativa', 'valeria.ortiz@example.com', NULL, '2000-04-07', '2025-07-10', 'Administración', 'Activo', 'Apoyo administrativo'),
(20, 'Ricardo', 'Calle', 'Mendoza', '7854115', '71234515', 'Zona Villa Dolores, El Alto', 'Encargado de almacén', 'ricardo.calle@example.com', NULL, '1989-08-29', '2023-09-15', 'Logística', 'Activo', 'Control de inventario'),
(21, 'Gabriela', 'Navarro', 'Lima', '7854116', '71234516', 'Zona Achumani, La Paz', 'Vendedora', 'gabriela.navarro@example.com', NULL, '1995-06-03', '2025-08-01', 'Ventas', 'Activo', 'Atención al cliente'),
(22, 'Pablo', 'Villarroel', 'Soto', '7854117', '71234517', 'Zona Miraflores, La Paz', 'Supervisor', 'pablo.villarroel@example.com', NULL, '1986-02-22', '2023-05-20', 'Ventas', 'Activo', 'Supervisión comercial'),
(23, 'Natalia', 'Cárdenas', 'Rojas', '7854118', '71234518', 'Zona Calacoto, La Paz', 'Auxiliar contable', 'natalia.cardenas@example.com', NULL, '1998-11-14', '2025-09-05', 'Contabilidad', 'Activo', 'Apoyo contable'),
(24, 'Eduardo', 'López', 'Mamani', '7854119', '71234519', 'Zona 16 de Julio, El Alto', 'Mecánico', 'eduardo.lopez@example.com', NULL, '1990-03-09', '2024-01-15', 'Mantenimiento', 'Activo', 'Mantenimiento preventivo'),
(25, 'Andrea', 'Flores', 'Gutiérrez', '7854120', '71234520', 'Zona Obrajes, La Paz', 'Vendedora', 'andrea.flores@example.com', NULL, '1997-09-27', '2025-10-01', 'Ventas', 'Activo', 'Atención comercial');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `importaciones`
--

CREATE TABLE `importaciones` (
  `id_importacion` int(11) NOT NULL,
  `fecha_importacion` date NOT NULL,
  `pais_origen` varchar(50) NOT NULL,
  `costo_total` decimal(12,2) NOT NULL,
  `estado` varchar(20) NOT NULL,
  `id_proveedor` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `importaciones`
--

INSERT INTO `importaciones` (`id_importacion`, `fecha_importacion`, `pais_origen`, `costo_total`, `estado`, `id_proveedor`) VALUES
(1, '2026-01-07', 'Japon', 55000.00, 'Cancelada', 2),
(3, '2026-02-15', 'Japon', 85000.00, 'En tránsito', 2),
(4, '2023-02-02', 'China', 450000.00, 'En tránsito', 3),
(5, '2024-01-15', 'Japón', 185000.00, 'Recibida', 1),
(6, '2024-02-22', 'China', 125000.00, 'Recibida', 2),
(7, '2024-03-10', 'Estados Unidos', 210000.00, 'Recibida', 3),
(8, '2024-04-18', 'Japón', 195000.00, 'Recibida', 1),
(9, '2024-05-25', 'Corea del Sur', 165000.00, 'Recibida', 2),
(10, '2024-06-12', 'Japón', 230000.00, 'Recibida', 3),
(11, '2024-07-20', 'China', 145000.00, 'Recibida', 1),
(12, '2024-08-14', 'Estados Unidos', 275000.00, 'Recibida', 2),
(13, '2024-09-28', 'Japón', 190000.00, 'Recibida', 3),
(14, '2024-10-16', 'Corea del Sur', 220000.00, 'Recibida', 1),
(15, '2024-11-21', 'Japón', 250000.00, 'Recibida', 2),
(16, '2024-12-09', 'China', 155000.00, 'Recibida', 3),
(17, '2025-01-17', 'Japón', 285000.00, 'Recibida', 1),
(18, '2025-02-26', 'Estados Unidos', 320000.00, 'Recibida', 2),
(19, '2025-03-13', 'Corea del Sur', 175000.00, 'Recibida', 3),
(20, '2025-04-29', 'Japón', 245000.00, 'Recibida', 1),
(21, '2025-05-19', 'China', 165000.00, 'Recibida', 2),
(22, '2025-06-24', 'Japón', 295000.00, 'Recibida', 3),
(23, '2025-07-11', 'Estados Unidos', 350000.00, 'Recibida', 1),
(24, '2025-08-23', 'Corea del Sur', 215000.00, 'Recibida', 2),
(25, '2025-09-15', 'Japón', 275000.00, 'Recibida', 3),
(26, '2025-10-27', 'China', 185000.00, 'Recibida', 1),
(27, '2025-11-18', 'Japón', 310000.00, 'Recibida', 2),
(28, '2025-12-12', 'Estados Unidos', 265000.00, 'Recibida', 3),
(29, '2026-01-20', 'Japón', 330000.00, 'Recibida', 1),
(30, '2026-03-05', 'China', 195000.00, 'Recibida', 2),
(31, '2026-05-14', 'Corea del Sur', 285000.00, 'En tránsito', 3),
(32, '2026-07-22', 'Japón', 365000.00, 'En tránsito', 1),
(33, '2026-09-16', 'Estados Unidos', 295000.00, 'En tránsito', 2),
(34, '2026-11-25', 'Japón', 390000.00, 'En tránsito', 3),
(35, '2024-01-15', 'Japón', 185000.00, 'Recibida', 1),
(36, '2024-02-22', 'China', 125000.00, 'Recibida', 2),
(37, '2024-03-10', 'Estados Unidos', 210000.00, 'Recibida', 3),
(38, '2024-04-18', 'Japón', 195000.00, 'Recibida', 1),
(39, '2024-05-25', 'Corea del Sur', 165000.00, 'Recibida', 2),
(40, '2024-06-12', 'Japón', 230000.00, 'Recibida', 3),
(41, '2024-07-20', 'China', 145000.00, 'Recibida', 1),
(42, '2024-08-14', 'Estados Unidos', 275000.00, 'Recibida', 2),
(43, '2024-09-28', 'Japón', 190000.00, 'Recibida', 3),
(44, '2024-10-16', 'Corea del Sur', 220000.00, 'Recibida', 1),
(45, '2024-11-21', 'Japón', 250000.00, 'Recibida', 2),
(46, '2024-12-09', 'China', 155000.00, 'Recibida', 3),
(47, '2025-01-17', 'Japón', 285000.00, 'Recibida', 1),
(48, '2025-02-26', 'Estados Unidos', 320000.00, 'Recibida', 2),
(49, '2025-03-13', 'Corea del Sur', 175000.00, 'Recibida', 3),
(50, '2025-04-29', 'Japón', 245000.00, 'Recibida', 1),
(51, '2025-05-19', 'China', 165000.00, 'Recibida', 2),
(52, '2025-06-24', 'Japón', 295000.00, 'Recibida', 3),
(53, '2025-07-11', 'Estados Unidos', 350000.00, 'Recibida', 1),
(54, '2025-08-23', 'Corea del Sur', 215000.00, 'Recibida', 2),
(55, '2025-09-15', 'Japón', 275000.00, 'Recibida', 3),
(56, '2025-10-27', 'China', 185000.00, 'Recibida', 1),
(57, '2025-11-18', 'Japón', 310000.00, 'Recibida', 2),
(58, '2025-12-12', 'Estados Unidos', 265000.00, 'Recibida', 3),
(59, '2026-01-20', 'Japón', 330000.00, 'Recibida', 1),
(60, '2026-03-05', 'China', 195000.00, 'Recibida', 2),
(61, '2026-05-14', 'Corea del Sur', 285000.00, 'En tránsito', 3),
(62, '2026-07-22', 'Japón', 365000.00, 'En tránsito', 1),
(63, '2026-09-16', 'Estados Unidos', 295000.00, 'En tránsito', 2),
(64, '2026-11-25', 'Japón', 390000.00, 'En tránsito', 3);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `pagos`
--

CREATE TABLE `pagos` (
  `id_pago` int(11) NOT NULL,
  `fecha_pago` date NOT NULL,
  `monto` decimal(12,2) NOT NULL,
  `metodo_pago` varchar(30) NOT NULL,
  `referencia` varchar(50) DEFAULT NULL,
  `id_venta` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `pagos`
--

INSERT INTO `pagos` (`id_pago`, `fecha_pago`, `monto`, `metodo_pago`, `referencia`, `id_venta`) VALUES
(1, '2026-11-22', 90000.00, 'Depósito', '888744', 1),
(2, '2026-11-22', 5000.00, 'Efectivo', NULL, 1),
(3, '2026-11-22', 155000.00, 'Efectivo', NULL, 2),
(4, '2026-11-22', 100000.00, 'Transferencia', '78454', 3),
(6, '2026-11-22', 300000.00, 'Efectivo', NULL, 3),
(7, '2026-11-22', 5000.00, 'Efectivo', NULL, 5),
(8, '2026-11-22', 12000.00, 'Depósito', '5741', 5),
(9, '2026-11-22', 5400.00, 'Efectivo', NULL, 6),
(10, '2026-11-22', 100.00, 'Depósito', '777784', 6),
(11, '2026-11-22', 500.00, 'Efectivo', NULL, 5),
(12, '2026-12-03', 100000.00, 'Transferencia', '75844', 7),
(13, '2026-12-03', 100000.00, 'Efectivo', NULL, 8),
(14, '2026-12-03', 50000.00, 'Transferencia', '4565454', 8);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `proveedores`
--

CREATE TABLE `proveedores` (
  `id_proveedor` int(11) NOT NULL,
  `nombre_empresa` varchar(100) NOT NULL,
  `pais` varchar(50) NOT NULL,
  `telefono` varchar(15) DEFAULT NULL,
  `correo` varchar(100) DEFAULT NULL,
  `direccion` varchar(150) DEFAULT NULL,
  `estado` tinyint(1) NOT NULL DEFAULT 1
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `proveedores`
--

INSERT INTO `proveedores` (`id_proveedor`, `nombre_empresa`, `pais`, `telefono`, `correo`, `direccion`, `estado`) VALUES
(1, 'Importadora Andina S.R.L', 'Bolivia', '76543210', 'contacto@importadoraandina.com', 'Av. 6 de Marzo, El Alto', 1),
(2, 'Auto Partes Japon Ltd.', 'Japón', '78901234', 'ventas@autopartsjapan.com', 'Tokio, Japón', 1),
(3, 'Global Motors Trading', 'China', '71234567', 'info@globalmotors.com', 'Shanghái, China', 1);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `roles`
--

CREATE TABLE `roles` (
  `id_rol` int(11) NOT NULL,
  `nombre` varchar(30) NOT NULL,
  `descripcion` varchar(100) DEFAULT NULL,
  `estado` tinyint(1) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `roles`
--

INSERT INTO `roles` (`id_rol`, `nombre`, `descripcion`, `estado`) VALUES
(1, 'Administrador', 'Acceso completo al sistema', 1),
(2, 'vendedor', '', 1),
(3, 'Mecanico', 'Mecanico de la importadora', 1);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `usuarios`
--

CREATE TABLE `usuarios` (
  `id_usuario` int(11) NOT NULL,
  `username` varchar(50) NOT NULL,
  `password_hash` varchar(255) NOT NULL,
  `id_rol` int(11) NOT NULL,
  `id_empleado` int(11) DEFAULT NULL,
  `estado` tinyint(1) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `usuarios`
--

INSERT INTO `usuarios` (`id_usuario`, `username`, `password_hash`, `id_rol`, `id_empleado`, `estado`) VALUES
(1, 'admin', 'scrypt:32768:8:1$StF6u5aS2oz34ame$33db73cc71b29eb7724b826fe7c7f9ff6cf03175a817b669e6e143426a00b1cd13cd49697e67082fcf497f503a3cbcd1f38a8be48a54a1ea6f3ee239d57bb452', 1, NULL, 1),
(2, 'empleado2', 'scrypt:32768:8:1$lDqUlUWcFSagnbms$b9efcd191b5cd2c71ce599f7e1f2fd1f96fa68a52a245af38d8403b3767923fd4b63a389657fb9b970289993be20c582cff6cf36284514c0f8495ae17d0fbbaf', 2, 1, 1),
(3, 'ramosamaru', 'scrypt:32768:8:1$GR8p0TQ5JWbgjda2$2f1d4320595c63d18b3adadb884d1fd7b28c6abd96349ec7c3f7fe785631afda632063d78bdf70ed7bc301c0b04e9655fad3c42fe7edf98a959d7fdc3e52980c', 1, 3, 1),
(4, 'Sara', 'scrypt:32768:8:1$v8G4rNwzIy0rIqFh$c4cd80d0b6559a0456e82a4f4eeb89195f46cec88de681ba983d02beb02375ac8578dfb8e8f81d3408ad24450fabc9327acdd9ffea461d09632bf934b39c81bd', 2, 4, 1),
(5, 'alan', 'scrypt:32768:8:1$2w6vOCQSDQFNJfdv$2427238d74636e77b7dda5b586dcd43e60c1ebb6396411a9c6b7a24cdcfa07804681f8bad16471d0eef1513bae0cecce915ffcda5c182d2605e814137f3dcd71', 2, 2, 1),
(6, 'anagutierrez', 'scrypt:32768:8:1$BH9PsKUvGbJpWFnn$68c5dd2e5d77999218ac3bd719a640dcfc14322a7aa31bf355e670161d16232d1009940a6c05941b2b14ba8e0ece5a3161d471d0f4421de1135483d9eb314ae2', 2, 9, 1),
(7, 'migueltorrez', 'scrypt:32768:8:1$HjOxHlxMqynlqn64$7714611a184ac82d1713b94dc34f561c06108ffe2721f934a9b4de595cb35e9d39c69207274bc7dcedfe259a870e2ca21caf7c70a078f1bae18ae95591634eaf', 2, 12, 1);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `vehiculos`
--

CREATE TABLE `vehiculos` (
  `id_vehiculo` int(11) NOT NULL,
  `marca` varchar(50) NOT NULL,
  `modelo` varchar(50) NOT NULL,
  `anio` int(11) NOT NULL,
  `color` varchar(30) DEFAULT NULL,
  `numero_chasis` varchar(50) NOT NULL,
  `precio_compra` decimal(12,2) NOT NULL,
  `precio_venta` decimal(12,2) NOT NULL,
  `estado` varchar(20) NOT NULL,
  `id_importacion` int(11) NOT NULL,
  `imagen` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `vehiculos`
--

INSERT INTO `vehiculos` (`id_vehiculo`, `marca`, `modelo`, `anio`, `color`, `numero_chasis`, `precio_compra`, `precio_venta`, `estado`, `id_importacion`, `imagen`) VALUES
(1, 'Toyota', 'Caldina', 1996, 'Negro', '3esadf', 85000.00, 95000.00, 'Vendido', 3, 'uploads/vehiculos/vehiculo_20261122190107125217.webp'),
(2, 'Toyota', 'Rav-4', 2020, 'Rojo', '#484215581', 550000.00, 660000.00, 'Vendido', 1, 'uploads/vehiculos/vehiculo_20261122205148488532.webp'),
(3, 'Susuki', 'S-Cross white front', 2024, 'Blanco', '#232432', 450000.00, 500000.00, 'Vendido', 4, 'uploads/vehiculos/vehiculo_20261122205637295452.webp'),
(4, 'easdf', 'aSD', 2000, 'SDFASD', '23423', 344455.00, 45354343.00, 'Vendido', 4, 'uploads/vehiculos/vehiculo_20261122211446500250.webp'),
(5, 'Toyota', 'Corolla', 2024, 'Blanco', 'CHASIS001', 18000.00, 22000.00, 'Disponible', 1, NULL),
(6, 'Hyundai', 'Tucson', 2023, 'Negro', 'CHASIS002', 21000.00, 26000.00, 'Disponible', 1, NULL),
(7, 'Kia', 'Sportage', 2024, 'Gris', 'CHASIS003', 22000.00, 27500.00, 'Disponible', 1, NULL),
(8, 'Nissan', 'Versa', 2023, 'Rojo', 'CHASIS004', 14000.00, 17500.00, 'Vendido', 1, NULL),
(9, 'Toyota', 'RAV4', 2020, 'Blanco', 'JTM20200000000001', 125000.00, 145000.00, 'Disponible', 1, NULL),
(10, 'Toyota', 'Corolla', 2019, 'Plata', 'JTN20190000000002', 85000.00, 102000.00, 'Disponible', 3, NULL),
(11, 'Toyota', 'Hilux', 2021, 'Gris', 'JTF20210000000003', 175000.00, 205000.00, 'Disponible', 4, NULL),
(12, 'Toyota', 'Land Cruiser Prado', 2018, 'Negro', 'JTE20180000000004', 195000.00, 225000.00, 'Disponible', 5, NULL),
(13, 'Toyota', 'Yaris', 2022, 'Rojo', 'JTD20220000000005', 78000.00, 95000.00, 'Disponible', 6, NULL),
(14, 'Nissan', 'X-Trail', 2020, 'Negro', 'JN120200000000006', 115000.00, 138000.00, 'Disponible', 7, NULL),
(15, 'Nissan', 'Versa', 2021, 'Blanco', '3N120210000000007', 72000.00, 89000.00, 'Disponible', 8, NULL),
(16, 'Nissan', 'Frontier', 2019, 'Gris', 'JN620190000000008', 145000.00, 172000.00, 'Disponible', 9, NULL),
(17, 'Nissan', 'Kicks', 2022, 'Azul', '3N120220000000009', 95000.00, 115000.00, 'Disponible', 10, NULL),
(18, 'Nissan', 'Sentra', 2018, 'Plata', '3N120180000000010', 68000.00, 83000.00, 'Disponible', 11, NULL),
(19, 'Honda', 'CR-V', 2020, 'Blanco', 'SHS20200000000011', 130000.00, 155000.00, 'Disponible', 12, NULL),
(20, 'Honda', 'Civic', 2019, 'Negro', 'SHH20190000000012', 92000.00, 110000.00, 'Disponible', 13, NULL),
(21, 'Honda', 'Fit', 2018, 'Rojo', 'GE820180000000013', 65000.00, 79000.00, 'Disponible', 14, NULL),
(22, 'Honda', 'HR-V', 2021, 'Gris', '3CZ20210000000014', 108000.00, 130000.00, 'Disponible', 15, NULL),
(23, 'Honda', 'Accord', 2017, 'Azul', '1HG20170000000015', 95000.00, 113000.00, 'Vendido', 16, NULL),
(24, 'Hyundai', 'Tucson', 2021, 'Blanco', 'KMH20210000000016', 120000.00, 145000.00, 'Disponible', 17, NULL),
(25, 'Hyundai', 'Accent', 2019, 'Plata', 'KMH20190000000017', 70000.00, 85000.00, 'Disponible', 18, NULL),
(26, 'Hyundai', 'Santa Fe', 2020, 'Negro', 'KMH20200000000018', 145000.00, 172000.00, 'Disponible', 19, NULL),
(27, 'Hyundai', 'Elantra', 2018, 'Gris', 'KMH20180000000019', 78000.00, 93000.00, 'Disponible', 20, NULL),
(28, 'Hyundai', 'Creta', 2022, 'Rojo', 'MAL20220000000020', 98000.00, 118000.00, 'Disponible', 21, NULL),
(29, 'Suzuki', 'Vitara', 2020, 'Blanco', 'TSM20200000000021', 85000.00, 103000.00, 'Disponible', 22, NULL),
(30, 'Suzuki', 'Swift', 2021, 'Rojo', 'TSM20210000000022', 62000.00, 76000.00, 'Disponible', 23, NULL),
(31, 'Suzuki', 'Jimny', 2022, 'Verde', 'JS320220000000023', 105000.00, 128000.00, 'Disponible', 24, NULL),
(32, 'Suzuki', 'Baleno', 2019, 'Plata', 'MA320190000000024', 68000.00, 82000.00, 'Disponible', 25, NULL),
(33, 'Suzuki', 'Grand Vitara', 2018, 'Negro', 'JS320180000000025', 90000.00, 108000.00, 'Disponible', 26, NULL),
(34, 'Mazda', 'CX-5', 2021, 'Rojo', 'JM320210000000026', 135000.00, 160000.00, 'Disponible', 27, NULL),
(35, 'Mazda', 'Mazda 3', 2020, 'Gris', 'JM120200000000027', 90000.00, 108000.00, 'Disponible', 28, NULL),
(36, 'Mazda', 'CX-3', 2019, 'Blanco', 'JM120190000000028', 95000.00, 113000.00, 'Disponible', 29, NULL),
(37, 'Mazda', 'CX-9', 2018, 'Negro', 'JM320180000000029', 155000.00, 185000.00, 'Disponible', 30, NULL),
(38, 'Mazda', 'Mazda 2', 2022, 'Azul', 'JM120220000000030', 72000.00, 87000.00, 'Disponible', 31, NULL),
(39, 'Mitsubishi', 'Outlander', 2020, 'Plata', 'JA420200000000031', 125000.00, 150000.00, 'Disponible', 32, NULL),
(40, 'Mitsubishi', 'L200', 2021, 'Blanco', 'MMB20210000000032', 155000.00, 185000.00, 'Disponible', 33, NULL),
(41, 'Mitsubishi', 'ASX', 2019, 'Gris', 'JA420190000000033', 100000.00, 120000.00, 'Disponible', 34, NULL),
(42, 'Mitsubishi', 'Montero', 2017, 'Negro', 'V9820170000000034', 165000.00, 195000.00, 'Disponible', 35, NULL),
(43, 'Mitsubishi', 'Mirage', 2020, 'Rojo', 'ML320200000000035', 58000.00, 72000.00, 'Disponible', 36, NULL),
(44, 'Kia', 'Sportage', 2021, 'Blanco', 'KND20210000000036', 118000.00, 142000.00, 'Disponible', 37, NULL),
(45, 'Kia', 'Rio', 2019, 'Plata', 'KNAD2019000000037', 68000.00, 82000.00, 'Vendido', 38, NULL),
(46, 'Kia', 'Sorento', 2020, 'Negro', 'KND20200000000038', 145000.00, 175000.00, 'Disponible', 39, NULL),
(47, 'Kia', 'Cerato', 2018, 'Gris', 'KNA20180000000039', 75000.00, 90000.00, 'Vendido', 40, NULL),
(48, 'Kia', 'Seltos', 2022, 'Azul', 'KND20220000000040', 105000.00, 128000.00, 'Disponible', 41, NULL),
(49, 'Volkswagen', 'Tiguan', 2020, 'Blanco', 'WVG20200000000041', 135000.00, 160000.00, 'Disponible', 42, NULL),
(50, 'Volkswagen', 'Golf', 2019, 'Negro', 'WVW20190000000042', 95000.00, 112000.00, 'Disponible', 43, NULL),
(51, 'Subaru', 'Forester', 2021, 'Verde', 'JF120210000000043', 140000.00, 168000.00, 'Disponible', 44, NULL),
(52, 'Subaru', 'XV', 2020, 'Naranja', 'JF120200000000044', 110000.00, 132000.00, 'Disponible', 45, NULL),
(53, 'Ford', 'Ranger', 2022, 'Azul', '1FT20220000000045', 180000.00, 215000.00, 'Vendido', 46, NULL);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `ventas`
--

CREATE TABLE `ventas` (
  `id_venta` int(11) NOT NULL,
  `fecha_venta` date NOT NULL,
  `total` decimal(12,2) NOT NULL,
  `estado` varchar(20) NOT NULL,
  `id_cliente` int(11) NOT NULL,
  `id_empleado` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Volcado de datos para la tabla `ventas`
--

INSERT INTO `ventas` (`id_venta`, `fecha_venta`, `total`, `estado`, `id_cliente`, `id_empleado`) VALUES
(1, '2026-11-22', 95000.00, 'Confirmada', 1, 3),
(2, '2026-11-22', 660000.00, 'Confirmada', 5, 3),
(3, '2026-11-22', 500000.00, 'Confirmada', 5, 4),
(5, '2026-11-22', 17500.00, 'Pendiente', 1, 2),
(6, '2026-11-22', 45354343.00, 'Confirmada', 6, 2),
(7, '2026-12-03', 172000.00, 'Confirmada', 16, 12),
(8, '2026-12-03', 328000.00, 'Confirmada', 24, 12);

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `alembic_version`
--
ALTER TABLE `alembic_version`
  ADD PRIMARY KEY (`version_num`);

--
-- Indices de la tabla `clientes`
--
ALTER TABLE `clientes`
  ADD PRIMARY KEY (`id_cliente`),
  ADD UNIQUE KEY `ci` (`ci`);

--
-- Indices de la tabla `detalle_venta`
--
ALTER TABLE `detalle_venta`
  ADD PRIMARY KEY (`id_detalle`),
  ADD UNIQUE KEY `id_vehiculo` (`id_vehiculo`),
  ADD KEY `id_venta` (`id_venta`);

--
-- Indices de la tabla `empleados`
--
ALTER TABLE `empleados`
  ADD PRIMARY KEY (`id_empleado`);

--
-- Indices de la tabla `importaciones`
--
ALTER TABLE `importaciones`
  ADD PRIMARY KEY (`id_importacion`),
  ADD KEY `id_proveedor` (`id_proveedor`);

--
-- Indices de la tabla `pagos`
--
ALTER TABLE `pagos`
  ADD PRIMARY KEY (`id_pago`),
  ADD KEY `id_venta` (`id_venta`);

--
-- Indices de la tabla `proveedores`
--
ALTER TABLE `proveedores`
  ADD PRIMARY KEY (`id_proveedor`);

--
-- Indices de la tabla `roles`
--
ALTER TABLE `roles`
  ADD PRIMARY KEY (`id_rol`),
  ADD UNIQUE KEY `nombre` (`nombre`);

--
-- Indices de la tabla `usuarios`
--
ALTER TABLE `usuarios`
  ADD PRIMARY KEY (`id_usuario`),
  ADD UNIQUE KEY `username` (`username`),
  ADD UNIQUE KEY `id_empleado` (`id_empleado`),
  ADD KEY `id_rol` (`id_rol`);

--
-- Indices de la tabla `vehiculos`
--
ALTER TABLE `vehiculos`
  ADD PRIMARY KEY (`id_vehiculo`),
  ADD UNIQUE KEY `numero_chasis` (`numero_chasis`),
  ADD KEY `id_importacion` (`id_importacion`);

--
-- Indices de la tabla `ventas`
--
ALTER TABLE `ventas`
  ADD PRIMARY KEY (`id_venta`),
  ADD KEY `id_cliente` (`id_cliente`),
  ADD KEY `id_empleado` (`id_empleado`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `clientes`
--
ALTER TABLE `clientes`
  MODIFY `id_cliente` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=37;

--
-- AUTO_INCREMENT de la tabla `detalle_venta`
--
ALTER TABLE `detalle_venta`
  MODIFY `id_detalle` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=13;

--
-- AUTO_INCREMENT de la tabla `empleados`
--
ALTER TABLE `empleados`
  MODIFY `id_empleado` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=26;

--
-- AUTO_INCREMENT de la tabla `importaciones`
--
ALTER TABLE `importaciones`
  MODIFY `id_importacion` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=65;

--
-- AUTO_INCREMENT de la tabla `pagos`
--
ALTER TABLE `pagos`
  MODIFY `id_pago` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=15;

--
-- AUTO_INCREMENT de la tabla `proveedores`
--
ALTER TABLE `proveedores`
  MODIFY `id_proveedor` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT de la tabla `roles`
--
ALTER TABLE `roles`
  MODIFY `id_rol` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT de la tabla `usuarios`
--
ALTER TABLE `usuarios`
  MODIFY `id_usuario` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT de la tabla `vehiculos`
--
ALTER TABLE `vehiculos`
  MODIFY `id_vehiculo` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=54;

--
-- AUTO_INCREMENT de la tabla `ventas`
--
ALTER TABLE `ventas`
  MODIFY `id_venta` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;

--
-- Restricciones para tablas volcadas
--

--
-- Filtros para la tabla `detalle_venta`
--
ALTER TABLE `detalle_venta`
  ADD CONSTRAINT `detalle_venta_ibfk_1` FOREIGN KEY (`id_vehiculo`) REFERENCES `vehiculos` (`id_vehiculo`),
  ADD CONSTRAINT `detalle_venta_ibfk_2` FOREIGN KEY (`id_venta`) REFERENCES `ventas` (`id_venta`);

--
-- Filtros para la tabla `importaciones`
--
ALTER TABLE `importaciones`
  ADD CONSTRAINT `importaciones_ibfk_1` FOREIGN KEY (`id_proveedor`) REFERENCES `proveedores` (`id_proveedor`);

--
-- Filtros para la tabla `pagos`
--
ALTER TABLE `pagos`
  ADD CONSTRAINT `pagos_ibfk_1` FOREIGN KEY (`id_venta`) REFERENCES `ventas` (`id_venta`);

--
-- Filtros para la tabla `usuarios`
--
ALTER TABLE `usuarios`
  ADD CONSTRAINT `usuarios_ibfk_1` FOREIGN KEY (`id_empleado`) REFERENCES `empleados` (`id_empleado`),
  ADD CONSTRAINT `usuarios_ibfk_2` FOREIGN KEY (`id_rol`) REFERENCES `roles` (`id_rol`);

--
-- Filtros para la tabla `vehiculos`
--
ALTER TABLE `vehiculos`
  ADD CONSTRAINT `vehiculos_ibfk_1` FOREIGN KEY (`id_importacion`) REFERENCES `importaciones` (`id_importacion`);

--
-- Filtros para la tabla `ventas`
--
ALTER TABLE `ventas`
  ADD CONSTRAINT `ventas_ibfk_1` FOREIGN KEY (`id_cliente`) REFERENCES `clientes` (`id_cliente`),
  ADD CONSTRAINT `ventas_ibfk_2` FOREIGN KEY (`id_empleado`) REFERENCES `empleados` (`id_empleado`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;

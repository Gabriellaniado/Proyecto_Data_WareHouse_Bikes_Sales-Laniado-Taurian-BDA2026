# Data Warehouse de ventas de bicicletas

Trabajo de Base de Datos II (BDA 2026) de **Francisco Taurian** y **Gabriel Laniado**.

Diseñamos e implementamos un Data Warehouse para una empresa dedicada a la venta de productos de ciclismo, siguiendo la metodología **Hefesto**. La fuente son 113.036 registros de ventas, de 2011 a julio de 2016, en 6 países.

## Qué hicimos

1. **Análisis de requerimientos:** definimos las preguntas de negocio, las perspectivas y los indicadores.
2. **Análisis de la fuente (OLTP):** relacionamos cada perspectiva e indicador con los campos del dataset.
3. **Modelo lógico:** armamos un esquema estrella con una tabla de hechos y cinco dimensiones.
4. **Integración de datos (ETL):** limpiamos y transformamos los datos con Python (pandas) y los cargamos en MySQL.
5. **Visualización:** creamos un tablero en Power BI.

## Preguntas que responde

- ¿Qué país generó el mayor ingreso por ventas en cada año?
- ¿Cuál es el producto más vendido por grupo etario y por género?
- ¿Qué categoría de productos genera más ganancia por año?
- ¿Qué producto generó la mayor ganancia?

## Modelo

| Tabla | Contenido |
|---|---|
| `f_Ventas` | Ganancia total y cantidad de productos vendidos |
| `d_Pais` | País |
| `d_Producto` | Producto y categoría |
| `d_Fecha` | Fecha |
| `d_GrupoEtario` | Grupo etario del cliente |
| `d_Genero` | Género del cliente |

`Ganancia_Total = Order_Quantity * Unit_Price - Cost`

## Tecnologías

Python (pandas, mysql-connector), MySQL, Power BI y draw.io.

## Archivos

| Archivo | Descripción |
|---|---|
| `Proyecto WareHouse Bikes_Sales(Taurian, Laniado).pdf` | Informe completo |
| `Modelo_conceptual_BDA.drawio` | Modelo conceptual |
| `tablas_dimensiones_BDA.drawio` | Tablas de dimensiones |
| `Script Creacion DatawareHouse.sql` | Creación de la base y las tablas |
| `Bike Sales/sales_bikes.csv` | Datos de origen |
| `Bike Sales/sales_cleaned.csv` | Datos transformados |
| `Bike Sales/transformacion_ETL.py` | Limpieza y transformación |
| `Bike Sales/carga_datos.py` | Carga en MySQL |
| `PBI_Bikes_Sales.pbix` / `.pdf` | Tablero de Power BI y su exportación |

## Cómo ejecutarlo

1. Ejecutar `Script Creacion DatawareHouse.sql` en MySQL.
2. Instalar las dependencias: `pip install pandas mysql-connector-python`
3. Desde la carpeta `Bike Sales`, ejecutar `python transformacion_ETL.py`.
4. Completar los datos de conexión en `Bike Sales/carga_datos.py`.
5. Desde la carpeta `Bike Sales`, ejecutar `python carga_datos.py`.

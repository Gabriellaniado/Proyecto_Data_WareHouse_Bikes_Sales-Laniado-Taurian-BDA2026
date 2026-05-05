import pandas as pd
import mysql.connector
from mysql.connector import Error

def load_data_to_datawarehouse(csv_file_path: str, db_config: dict):
    """
    Carga los datos del archivo CSV limpio a las tablas del data warehouse en MySQL.
    Incluye corrección para 'caching_sha2_password' y 'Unread result found'.
    """
    conn = None
    cursor = None
    
    
    try:
        # Conexión a la base de datos MySQL
        connect_config = db_config.copy()
        connect_config['auth_plugin'] = 'mysql_native_password'
        
        conn = mysql.connector.connect(**connect_config)
        if conn.is_connected():
            
            # --- FIX: Añadir buffered=True para solucionar 'Unread result found' ---
            cursor = conn.cursor(buffered=True)
            
            print(f"Conectado exitosamente a la base de datos: {db_config['database']}")
        else:
            print("No se pudo conectar a la base de datos.")
            return

        # Cargar el archivo CSV limpio
        df = pd.read_csv(csv_file_path)
        print(f"Archivo CSV '{csv_file_path}' cargado exitosamente.")

        # --- Carga de Dimensiones (Optimizada) ---

        print("\nCargando DimPais...")
        for pais in df['Country'].unique():
            cursor.execute("INSERT IGNORE INTO d_Pais (nombre_pais) VALUES (%s)", (pais,))
        conn.commit()
        print("DimPais cargada.")

        print("Cargando DimProducto...")
        for _, row in df[['Product', 'Product_Category']].drop_duplicates().iterrows():
            cursor.execute("INSERT IGNORE INTO d_Producto (nombre_producto, categoria_producto) VALUES (%s, %s)",
                           (row['Product'], row['Product_Category']))
        conn.commit()
        print("DimProducto cargada.")

        print("Cargando DimFecha...")
        for fecha in df['Date'].unique():
            cursor.execute("INSERT IGNORE INTO d_Fecha (fecha) VALUES (%s)", (str(fecha).split('T')[0],))
        conn.commit()
        print("DimFecha cargada.")
        
        print("Cargando DimGrupoEtario...")
        for grupo_etario in df['Age_Group'].unique():
            cursor.execute("INSERT IGNORE INTO d_GrupoEtario (nombre_grupo_etario) VALUES (%s)", (grupo_etario,))
        conn.commit()
        print("DimGrupoEtario cargada.")

        print("Cargando DimGenero...")
        for genero in df['Customer_Gender'].unique():
            cursor.execute("INSERT IGNORE INTO d_Genero (genero) VALUES (%s)", (genero,))
        conn.commit()
        print("DimGenero cargada.")

        # --- Carga de la Tabla de Hechos (FactVentas) ---
        print("\nCargando FactVentas...")
        total_rows = len(df)
        inserted_rows = 0
        for index, row in df.iterrows():
            
            # Obtener IDs de las dimensiones
            cursor.execute("SELECT id_pais FROM d_Pais WHERE nombre_pais = %s", (row['Country'],))
            id_pais_result = cursor.fetchone()

            cursor.execute("SELECT id_producto FROM d_Producto WHERE nombre_producto = %s", (row['Product'],))
            id_producto_result = cursor.fetchone()

            cursor.execute("SELECT id_fecha FROM d_Fecha WHERE fecha = %s", (str(row['Date']).split('T')[0],))
            id_fecha_result = cursor.fetchone()

            cursor.execute("SELECT id_grupo_etario FROM d_GrupoEtario WHERE nombre_grupo_etario = %s", (row['Age_Group'],))
            id_grupo_etario_result = cursor.fetchone()

            cursor.execute("SELECT id_genero FROM d_Genero WHERE genero = %s", (row['Customer_Gender'],))
            id_genero_result = cursor.fetchone()
            
            # Verificar que todos los IDs se encontraron
            if not all([id_pais_result, id_producto_result, id_fecha_result, id_grupo_etario_result, id_genero_result]):
                print(f"ADVERTENCIA: Se omitió la fila {index} por no encontrar un ID de dimensión (datos inconsistentes).")
                print(row)
                continue # Saltar esta fila

            # Extraer IDs
            id_pais = id_pais_result[0]
            id_producto = id_producto_result[0]
            id_fecha = id_fecha_result[0]
            id_grupo_etario = id_grupo_etario_result[0]
            id_genero = id_genero_result[0]
            
            # Insertar en FactVentas
            insert_fact_query = """
            INSERT INTO f_Ventas (
                id_pais, id_producto, id_fecha, id_grupo_etario, id_genero,
                ganancia_total, cantidad_productos_vendidos
            ) VALUES (%s, %s, %s, %s, %s, %s, %s)
            """
            cursor.execute(insert_fact_query, (
                id_pais, id_producto, id_fecha, id_grupo_etario, id_genero,
                row['Ganancia_Total'], row['Order_Quantity']
            ))
            inserted_rows += 1
            if inserted_rows % 1000 == 0: # Imprimir progreso
                print(f" {inserted_rows}/{total_rows} filas de hechos insertadas...")
                conn.commit()

        conn.commit()
        print(f"\nFactVentas cargada. Total de {inserted_rows} registros insertados.")

    except Exception as e: # --- FIX: Captura genérica de Exception para mejor depuración ---
        print(f"Error al conectar o cargar datos a MySQL: {e}")
        # Si el error ocurrió dentro del bucle, 'row' podría estar definida
        if 'row' in locals():
            print("\n--- Fila del CSV que pudo causar el error ---")
            print(row)
            
    finally:
        if cursor:
            cursor.close()
        if conn and conn.is_connected():
            conn.close()
            print("Conexión a MySQL cerrada.")

# --- Configuración de la Base de Datos ---
db_connection_config = {
    'host': 'localhost',
    'database': 'datawarehousebda',  
    'user': 'root',               
    'password': 'FranMySql1@'      
}

# --- Ruta del archivo CSV limpio ---
cleaned_csv_file = 'sales_cleaned.csv' # Asegúrate de que este archivo exista

# --- Ejecución del proceso de carga ---
load_data_to_datawarehouse(cleaned_csv_file, db_connection_config)


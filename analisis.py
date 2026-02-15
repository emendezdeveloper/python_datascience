import pandas as pd

mensaje = input("Ingrese el tipo de información que desea analizar:")
df = pd.read_csv('ventas.csv')

def imprimir_info(info):
    # Calcular total de venta una sola vez
    df['total_venta'] = df['cantidad'] * df['precio']
    match info:
        case "Leer":
            # 1. Leer datos desde un archivo CSV
            print('Primeras filas del DataFrame:')
            print(df.head())
        case "Dimensiones":
            # 2. Explorar los datos
            print('Dimensiones del DataFrame:')
            print(df.shape)  # Dimensiones del DataFrame
        case "Columnas":
            # 2.1 Columnas
            print('Columnas del DataFrame:')
            print(df.columns)
        case "Info":
            # 2.2 Información general
            print('Información general del DataFrame:')
            print(df.info())
        case "ventaProducto":
            # 3 Total de ventas por producto
            print(df[['producto','total_venta']])
        case "ventaGeneral":
            # 3.1 Total de ventas generales
            total_general = df["total_venta"].sum()
            print("\nTotal vendido:", total_general)
        case _:
            print("Información no reconocida.")
            return

imprimir_info(mensaje)        


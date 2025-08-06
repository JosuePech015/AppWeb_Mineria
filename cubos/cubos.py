import pandas as pd

# Ruta absoluta del archivo CSV
ruta_csv = r'C:\Users\adygg\OneDrive\Desktop\cubos\ventas.csv'

# Cargar datos con encoding corregido
df = pd.read_csv(ruta_csv, parse_dates=['Fecha'], encoding='latin1')
df['Mes'] = df['fecha'].dt.month
df['Año'] = df['fecha'].dt.year

# Mostrar datos base
print("=== Datos originales ===")
print(df)
print(f"\nTotal de registros cargados: {len(df)}")

# Crear cubo: Producto x Región x Mes
print("\n=== Cubo OLAP: Producto x Región x Mes ===")
cubo = pd.pivot_table(df, values='ventas', index=['producto'],
                      columns=['region', 'Mes'], aggfunc='sum', fill_value=0)
print(cubo)

# Slice: Producto A
print("\n=== Slice: Ventas del Producto A ===")
slice_A = df[df['producto'] == 'A']
print(slice_A)

# Dice: Productos A y B en Región Centro
print("\n=== Dice: Productos A y B en Región Centro ===")
dice = df[(df['producto'].isin(['A', 'B'])) & (df['region'] == 'Centro')]
print(dice)

# Roll-up: Ventas por Año y Producto
print("\n=== Roll-up: Ventas por Año y Producto ===")
rollup = df.groupby(['Año', 'producto'])['ventas'].sum().reset_index()
print(rollup)

# Drill-down: Ventas por Año, Mes y Producto
print("\n=== Drill-down: Ventas por Año, Mes y Producto ===")
drill = df.groupby(['Año', 'Mes', 'producto'])['ventas'].sum().reset_index()
print(drill)

# Pivot: Región vs Producto
print("\n=== Pivot: Ventas por Región y Producto ===")
pivot = df.pivot_table(values='ventas', index='region',
                       columns='producto', aggfunc='sum', fill_value=0)
print(pivot)

# Exportar los 5000 registros enriquecidos a Excel para Power BI
output_file = r'C:\Users\adygg\OneDrive\Desktop\cubos\ventas_completas_para_powerbi.xlsx'
df.to_excel(output_file, index=False)
print(f"\n✅ Archivo exportado exitosamente a: {output_file}")
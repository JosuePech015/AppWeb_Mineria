import pandas as pd
import plotly.express as px
import streamlit as st

# 🎨 Colores personalizados
colores = ['#E74C3C', '#F39C12', '#27AE60', '#2980B9', '#8E44AD']

# Configuración de la app
st.set_page_config(page_title="Cubo OLAP - Zurisaday y Josue", layout="wide")
st.markdown("""
    <h1 style='text-align: center; color: #8e44ad;'>📊 CUBO OLAP</h1>
    <h3 style='text-align: center; color: #2c3e50;'>Desarrollado por: <span style="color:#e74c3c">ZURISADAY GUERRERO</span> y <span style="color:#3498db">JOSUE PECH</span></h3>
    <hr style="border: 2px solid #8e44ad;">
""", unsafe_allow_html=True)

# Ruta del CSV
ruta_csv = r"C:\Users\adygg\OneDrive\Desktop\cubos\ventas.csv"

try:
    # Leer archivo y convertir fechas con formato explícito
    df = pd.read_csv(ruta_csv, encoding='latin1')
    df['Fecha'] = pd.to_datetime(df['Fecha'], format='%d/%m/%Y', errors='coerce')

    # Comprobación de errores en fechas
    if df['Fecha'].isnull().any():
        st.warning("⚠️ Algunas fechas no se pudieron convertir. Revisa el archivo CSV.")

    df['Mes'] = df['Fecha'].dt.month
    df['Año'] = df['Fecha'].dt.year

    if st.checkbox("👁️ Mostrar datos originales"):
        st.dataframe(df)

    # Slice
    st.subheader("🔹 Slice: Producto A")
    slice_A = df[df['Producto'] == 'A']
    st.dataframe(slice_A)
    st.plotly_chart(px.bar(slice_A, x='Región', y='Ventas', color='Región',
                           color_discrete_sequence=colores,
                           title="Ventas del Producto A por Región"),
                    use_container_width=True)

    # Dice
    st.subheader("🔸 Dice: Productos A y B en Región Centro")
    dice = df[(df['Producto'].isin(['A', 'B'])) & (df['Región'] == 'Centro')]
    st.dataframe(dice)
    st.plotly_chart(px.bar(dice, x='Producto', y='Ventas', color='Producto',
                           color_discrete_sequence=colores,
                           title="Ventas de A y B en Región Centro"),
                    use_container_width=True)

    # Roll-up
    st.subheader("⬆️ Roll-up: Ventas por Año y Producto")
    rollup = df.groupby(['Año', 'Producto'])['Ventas'].sum().reset_index()
    st.dataframe(rollup)
    st.plotly_chart(px.bar(rollup, x='Año', y='Ventas', color='Producto', barmode='group',
                           color_discrete_sequence=colores,
                           title="Ventas por Año y Producto"),
                    use_container_width=True)

    # Drill-down
    st.subheader("⬇️ Drill-down: Ventas por Año, Mes y Producto")
    drill = df.groupby(['Año', 'Mes', 'Producto'])['Ventas'].sum().reset_index()
    st.dataframe(drill)
    st.plotly_chart(px.bar(drill, x='Mes', y='Ventas', color='Producto', facet_col='Año',
                           color_discrete_sequence=colores,
                           title="Ventas por Año, Mes y Producto"),
                    use_container_width=True)

    # Pivot
    st.subheader("🔁 Pivot: Ventas por Región y Producto")
    pivot = df.pivot_table(values='Ventas', index='Región', columns='Producto', aggfunc='sum', fill_value=0)
    st.dataframe(pivot)
    pivot_chart = df.groupby(['Región', 'Producto'])['Ventas'].sum().reset_index()
    st.plotly_chart(px.bar(pivot_chart, x='Región', y='Ventas', color='Producto', barmode='group',
                           color_discrete_sequence=colores,
                           title="Ventas por Región y Producto"),
                    use_container_width=True)

    # Descarga
    st.download_button("📥 Descargar datos procesados (.csv)",
                       data=df.to_csv(index=False).encode('utf-8'),
                       file_name="ventas_procesadas.csv",
                       mime='text/csv')

except FileNotFoundError:
    st.error("❌ El archivo no fue encontrado en la ruta especificada.")
except Exception as e:
    st.error(f"⚠️ Ocurrió un error: {e}")
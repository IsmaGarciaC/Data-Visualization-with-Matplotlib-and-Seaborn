import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================
# Carga y Preparación de Datos
# ==========================================
df = pd.read_csv('superstore_dataset2012.csv')

# Inspección inicial (se imprimirá en la terminal)
print(df.head())
print(df.info())

# Transformación de fechas
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

# ==========================================
# Creación del Dashboard (Tablero 2x3 para 5 gráficas)
# ==========================================
# Configuración del lienzo para alojar las 5 gráficas necesarias de forma simétrica
fig, axes = plt.subplots(2, 3, figsize=(18, 12))
fig.suptitle('Superstore Sales Analysis Dashboard', fontsize=20, fontweight='bold', y=0.98)


# ------------------------------------------
# Cuadrante [0, 0]: Gráfica Univariada Matplotlib (Histograma)
# ------------------------------------------
axes[0, 0].hist(df['Sales'], bins=50, color='skyblue', edgecolor='black')
axes[0, 0].set_title('1. Distribution of Sales Volume (Matplotlib)', fontsize=11, fontweight='bold')
axes[0, 0].set_xlabel('Sales Value ($)')
axes[0, 0].set_ylabel('Frequency')
# CONCLUSIÓN: La distribución de las ventas está fuertemente sesgada a la derecha. 
# La inmensa mayoría de las órdenes son de montos bajos, mientras que unas pocas transacciones representan valores muy altos (outliers).


# ------------------------------------------
# Cuadrante [0, 1]: Gráfica Univariada Seaborn (Box Plot)
# ------------------------------------------
sns.boxplot(x='Category', y='Sales', data=df, ax=axes[0, 1], palette='Set2')
axes[0, 1].set_title('2. Sales Distribution by Product Category (Seaborn)', fontsize=11, fontweight='bold')
axes[0, 1].set_xlabel('Product Category')
axes[0, 1].set_ylabel('Sales Value ($)')
# CONCLUSIÓN: Al agrupar por categoría, podemos observar que "Technology" y "Furniture" 
# tienden a registrar los valores de venta individuales más altos en comparación con "Office Supplies".


# ------------------------------------------
# Cuadrante [0, 2]: Gráfica Bivariada Matplotlib (Scatter Plot)
# ------------------------------------------
axes[0, 2].scatter(df['Order Date'], df['Sales'], alpha=0.5, color='green')
axes[0, 2].set_title('3. Sales over Time (Matplotlib)', fontsize=11, fontweight='bold')
axes[0, 2].set_xlabel('Order Date')
axes[0, 2].set_ylabel('Sales Value ($)')
# Rotación de etiquetas de fecha para mejorar la legibilidad
for tick in axes[0, 2].get_xticklabels():
    tick.set_rotation(45)
# CONCLUSIÓN: Las ventas se mantienen constantes en densidad a lo largo del tiempo, 
# pero se observan picos excepcionales de alto valor en ciertos meses del periodo analizado.


# ------------------------------------------
# Cuadrante [1, 0]: Gráfica Bivariada Seaborn (Regression Plot)
# ------------------------------------------
sns.regplot(x='Sales', y='Profit', data=df, ax=axes[1, 0], 
            scatter_kws={'alpha':0.5, 'color':'gray'}, line_kws={'color':'red'})
axes[1, 0].set_title('4. Relationship: Sales vs. Profit Correlation (Seaborn)', fontsize=11, fontweight='bold')
axes[1, 0].set_xlabel('Sales Value ($)')
axes[1, 0].set_ylabel('Profit ($)')
# CONCLUSIÓN: Existe una relación positiva general entre Ventas y Ganancias (indicada por la línea roja). 
# Sin embargo, se observan transacciones con altas ventas que generaron pérdidas significativas (puntos en el cuadrante negativo de Profit).


# ------------------------------------------
# Cuadrante [1, 1]: Gráfica Multivariada Seaborn (Heatmap)
# ------------------------------------------
columnas_numericas = df[['Sales', 'Quantity', 'Discount', 'Profit', 'Shipping Cost']]
matriz_correlaciones = columnas_numericas.corr()

sns.heatmap(matriz_correlaciones, annot=True, cmap='coolwarm', fmt=".2f", ax=axes[1, 1], vmin=-1, vmax=1)
axes[1, 1].set_title('5. Correlation Heatmap of Numerical Variables (Seaborn)', fontsize=11, fontweight='bold')
# CONCLUSIÓN: El mapa de calor revela una correlación positiva muy alta (0.70+) entre 'Sales' y 'Shipping Cost'. 
# Por otro lado, el 'Discount' (Descuento) tiene una correlación negativa con el 'Profit', sugiriendo que aplicar descuentos agresivos reduce el margen de ganancia.


# ------------------------------------------
# Cuadrante [1, 2]: Eliminar espacio vacío sobrante
# ------------------------------------------
fig.delaxes(axes[1, 2])


# ==========================================
# Ajustes Finales y Guardado
# ==========================================
# Ajustar el diseño para que no se encimen los títulos y etiquetas
plt.tight_layout(rect=[0, 0, 1, 0.95])

# Guardar la figura como un archivo de imagen (Requisito indispensable)
plt.savefig('superstore_analysis_dashboard.png', dpi=300)
print("\n¡Tablero generado con éxito y guardado como 'superstore_analysis_dashboard.png'!")

# Mostrar el tablero final en pantalla
plt.show()

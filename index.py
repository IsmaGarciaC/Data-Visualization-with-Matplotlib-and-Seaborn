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
# Creación del Dashboard (Tablero 2x3 para 6 gráficas)
# ==========================================
# Configuración del lienzo para alojar las 6 gráficas 
fig, axes = plt.subplots(2, 3, figsize=(18, 12))
fig.suptitle('Superstore Sales Analysis Dashboard', fontsize=20, fontweight='bold', y=0.98)


# ------------------------------------------
# Cuadrante [0, 0]: Gráfica Univariada Matplotlib (Histograma)
# ------------------------------------------
axes[0, 0].hist(df['Sales'], bins=50, color='skyblue', edgecolor='black')
axes[0, 0].set_title('1. Distribution of Sales (Matplotlib)', fontsize=11, fontweight='bold')
axes[0, 0].set_xlabel('Sales Value ($)')
axes[0, 0].set_ylabel('Frequency')
# CONCLUSIÓN: La distribución de las ventas está sesgada a la derecha; predominan transacciones de bajo valor.


# ------------------------------------------
# Cuadrante [0, 1]: Gráfica Univariada Seaborn (Box Plot)
# ------------------------------------------
sns.boxplot(x='Category', y='Sales', data=df, ax=axes[0, 1], palette='Set2')
axes[0, 1].set_title('2. Sales by Category (Seaborn)', fontsize=11, fontweight='bold')
axes[0, 1].set_xlabel('Product Category')
axes[0, 1].set_ylabel('Sales Value ($)')
# CONCLUSIÓN: "Technology" y "Furniture" registran los valores atípicos de ventas más altos.


# ------------------------------------------
# Cuadrante [0, 2]: Gráfica Bivariada Matplotlib (Scatter Plot)
# ------------------------------------------
axes[0, 2].scatter(df['Order Date'], df['Sales'], alpha=0.5, color='green')
axes[0, 2].set_title('3. Sales over Time (Matplotlib)', fontsize=11, fontweight='bold')
axes[0, 2].set_xlabel('Order Date')
axes[0, 2].set_ylabel('Sales Value ($)')
for tick in axes[0, 2].get_xticklabels():
    tick.set_rotation(45)
# CONCLUSIÓN: Las ventas son constantes en densidad en el tiempo, pero existen picos fuertes en ciertos meses.


# ------------------------------------------
# Cuadrante [1, 0]: Gráfica Bivariada Seaborn (Regression Plot)
# ------------------------------------------
sns.regplot(x='Sales', y='Profit', data=df, ax=axes[1, 0], 
            scatter_kws={'alpha':0.5, 'color':'gray'}, line_kws={'color':'red'})
axes[1, 0].set_title('4. Sales vs. Profit Correlation (Seaborn)', fontsize=11, fontweight='bold')
axes[1, 0].set_xlabel('Sales Value ($)')
axes[1, 0].set_ylabel('Profit ($)')
# CONCLUSIÓN: Existe una relación positiva general entre ventas y ganancias, aunque con excepciones marcadas.


# ------------------------------------------
# Cuadrante [1, 1]: Gráfica Multivariada Seaborn (Heatmap)
# ------------------------------------------
columnas_numericas = df[['Sales', 'Quantity', 'Discount', 'Profit', 'Shipping Cost']]
matriz_correlaciones = columnas_numericas.corr()
sns.heatmap(matriz_correlaciones, annot=True, cmap='coolwarm', fmt=".2f", ax=axes[1, 1], vmin=-1, vmax=1)
axes[1, 1].set_title('5. Numerical Correlation (Seaborn)', fontsize=11, fontweight='bold')
# CONCLUSIÓN: 'Sales' y 'Shipping Cost' tienen una correlación fuerte positiva. 'Discount' y 'Profit' tienen correlación negativa.


# ------------------------------------------
# Cuadrante [1, 2]: Gráfica Multivariada Matplotlib (Scatter con Tercera Variable)
# ------------------------------------------
# ¡EL REQUISITO SOLUCIONADO! Usamos X (Ventas), Y (Ganancias) y Color (Descuento)
scatter_multi = axes[1, 2].scatter(df['Sales'], df['Profit'], c=df['Discount'], cmap='viridis', alpha=0.6)
axes[1, 2].set_title('6. Sales vs Profit by Discount (Matplotlib)', fontsize=11, fontweight='bold')
axes[1, 2].set_xlabel('Sales Value ($)')
axes[1, 2].set_ylabel('Profit ($)')

# Agregar una barra indicadora de color (Colorbar) para que se entienda la 3ra variable
cbar = fig.colorbar(scatter_multi, ax=axes[1, 2])
cbar.set_label('Discount Applied')

# CONCLUSIÓN: Esta vista multivariada muestra claramente que las transacciones con mayores descuentos 
# (puntos de colores más claros/amarillos) tienden a estar en el área de Profit negativo (pérdidas).


# ==========================================
# Ajustes Finales y Guardado
# ==========================================
# Ajustar el diseño para que no se encimen los títulos y etiquetas
plt.tight_layout(rect=[0, 0, 1, 0.95])

# Guardar la figura
plt.savefig('superstore_analysis_dashboard.png', dpi=300)
print("\n¡Tablero generado con éxito y guardado como 'superstore_analysis_dashboard.png'!")

# Mostrar
plt.show()

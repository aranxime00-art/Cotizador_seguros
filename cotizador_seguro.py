import streamlit as st
import numpy as np
import pandas as pd

st.title("Cotizador de Seguro de Vida")

# ------------------------
# Inputs del usuario
# ------------------------
edad = st.number_input("Edad", min_value=18, max_value=65, value=30)
sexo = st.selectbox("Sexo", ["Hombre", "Mujer"])
suma_asegurada = st.number_input("Suma Asegurada", min_value=10000, value=100000)
plazo = st.number_input("Plazo (años)", min_value=1, max_value=40, value=10)
tasa = st.number_input("Tasa de interés (%)", min_value=0.0, value=5.0)

# Convertir tasa
i = tasa / 100
v = 1 / (1 + i)

# ------------------------
# Tabla de mortalidad simulada
# ------------------------
edades = np.arange(0, 101)

# qx simple (crece con edad)
qx = 0.0005 + (edades / 100000)

tabla = pd.DataFrame({
    "edad": edades,
    "qx": qx
})

# ------------------------
# Cálculo actuarial
# ------------------------
def calcular_Ax(edad, plazo):
    Ax = 0
    px = 1

    for t in range(1, plazo + 1):
        q = tabla.loc[tabla["edad"] == edad + t - 1, "qx"].values[0]
        
        Ax += (v ** t) * px * q
        px *= (1 - q)

    return Ax

# ------------------------
# Botón de cálculo
# ------------------------
if st.button("Calcular cotización"):

    # Validaciones
    if edad + plazo > 100:
        st.error("El plazo excede la edad máxima de la tabla")
    else:
        Ax = calcular_Ax(edad, plazo)

        prima_riesgo = suma_asegurada * Ax

        # Cargas (ejemplo realista)
        gastos = 0.10
        margen = 0.05

        prima_total = prima_riesgo * (1 + gastos + margen)

        prima_mensual = prima_total / 12

        # Resultados
        st.subheader("Resultados")

        st.write(f"Prima de riesgo: ${prima_riesgo:,.2f}")
        st.write(f"Prima total anual: ${prima_total:,.2f}")
        st.write(f"Prima mensual: ${prima_mensual:,.2f}")
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.title("Matrix Transformation Web App")
st.write("Translation | Scaling | Rotation | Shearing | Reflection")

# Input titik
st.subheader("Input Koordinat Titik")
x = st.number_input("x", value=1.0)
y = st.number_input("y", value=1.0)

point = np.array([[x], [y]])

# Pilih operasi
operation = st.selectbox(
    "Pilih Operasi Matrix",
    ["Translation", "Scaling", "Rotation", "Shearing", "Reflection"]
)

if operation == "Translation":
    dx = st.number_input("dx", value=1.0)
    dy = st.number_input("dy", value=1.0)
    matrix = np.array([[1, 0, dx], [0, 1, dy], [0, 0, 1]])
    point_homo = np.array([[x], [y], [1]])
    result = matrix @ point_homo
    transformed = (result[0][0], result[1][0])

elif operation == "Scaling":
    sx = st.number_input("Scale X", value=2.0)
    sy = st.number_input("Scale Y", value=2.0)
    matrix = np.array([[sx, 0], [0, sy]])
    result = matrix @ point
    transformed = (result[0][0], result[1][0])

elif operation == "Rotation":
    theta = st.number_input("Angle (°)", value=45.0)
    rad = np.radians(theta)
    matrix = np.array([[np.cos(rad), -np.sin(rad)],
                       [np.sin(rad), np.cos(rad)]])
    result = matrix @ point
    transformed = (result[0][0], result[1][0])

elif operation == "Shearing":
    shx = st.number_input("Shear X", value=1.0)
    shy = st.number_input("Shear Y", value=0.0)
    matrix = np.array([[1, shx], [shy, 1]])
    result = matrix @ point
    transformed = (result[0][0], result[1][0])

elif operation == "Reflection":
    axis = st.selectbox("Pilih Arah", ["X-axis", "Y-axis"])
    if axis == "X-axis":
        matrix = np.array([[1, 0], [0, -1]])
    else:
        matrix = np.array([[-1, 0], [0, 1]])

    result = matrix @ point
    transformed = (result[0][0], result[1][0])

# Output
st.subheader("Hasil Transformasi")
st.write(f"**Koordinat Awal:** ({x}, {y})")
st.write(f"**Koordinat Baru:** {transformed}")

# Plot
fig, ax = plt.subplots()
ax.scatter([x], [y], label="Original", s=100)
ax.scatter([transformed[0]], [transformed[1]], label="Transformed", s=100)
ax.legend()
ax.grid(True)
ax.axhline(0, color='black')
ax.axvline(0, color='black')

st.pyplot(fig)


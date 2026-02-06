import streamlit as st
import Funciones as fun

#agregamos un titulo
st.title("Aplicación de funciones")
#agregamos una barra para ingresar datos     v.min / v.max / valor inicial
capital = st.number_input("Ingrese el capital:",100, 10000, 1000) # dando parámetros
tiempo = st.number_input("Ingrese el tiempo:", value=12) #valor inicial
tasa_interes = st.number_input("Ingrese la tasa de interés:", value=0.05)
interes = fun.interes_simple(capital_inicial=capital,tasa_interes=tasa_interes,tiempo_meses=tiempo)
st.write("El interés simple es:", int(interes))
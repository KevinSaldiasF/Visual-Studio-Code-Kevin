#Programa_descuentos_medicamentos_y_despacho

# Valores base
MEDICAMENTOS = 60000
DESPACHO = 8000

#Entrada de datos
edad = int(input("Ingrese su edad: "))
tramo = input("Ingrese su tramo (A, B, C o D): ").upper()

#Variables de descuento
descuento_medicamentos = 0
descuento_despacho = 0

#Descuento en medicamentos según edad y tramo
if edad <= 30:
    if tramo in ["A", "B"]:
        descuento_medicamentos = 0.18
    elif tramo in ["C", "D"]:
        descuento_medicamentos = 0.12

elif 31 <= edad <= 60:
    if tramo in ["A", "B"]:
        descuento_medicamentos = 0.12
    elif tramo in ["C", "D"]:
        descuento_medicamentos = 0.08

#Mayores de 60 años => 0% descuento en medicamentos
else:
    descuento_medicamentos = 0

#Cálculo valor medicamentos
valor_medicamentos = MEDICAMENTOS - (MEDICAMENTOS * descuento_medicamentos)

#Descuento despacho
if tramo in ["A", "B"]:
    descuento_despacho += 0.10

if edad >= 55:
    descuento_despacho += 0.05

#Cálculo valor despacho
valor_despacho = DESPACHO - (DESPACHO * descuento_despacho)

#Mostrar resultados
print("\nResultados")
print("El valor de medicamentos es:", int(valor_medicamentos))
print("El valor del despacho es:", int(valor_despacho))
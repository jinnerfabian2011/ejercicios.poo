class CalculadoraIMC:
    def __init__(self, nombre, edad, peso, altura):
        self.nombre = nombre
        self.edad = edad
        self.peso = peso
        self.altura = altura

    def validar_datos(self):
        if self.peso <= 0 or self.altura <= 0 or self.edad <= 0:
            return False
        return True

    def calcular_imc(self):
        return self.peso / (self.altura ** 2)

    def clasificar_imc(self):
        imc = self.calcular_imc()   
        if imc < 18.5:
            return "Bajo peso"
        elif imc < 25:
            return "Peso normal"
        elif imc < 30:
            return "Sobrepeso"
        else:
            return "Obesidad"


print("=== CALCULAR EL IMC ===")

try:
    nombre = input("Ingrese su nombre: ")
    edad = int(input("Ingrese su edad: "))
    peso = float(input("Ingrese su peso en kilogramos (kg): "))
    altura = float(input("Ingrese su altura en metros (m): "))

    imc_calculadora = CalculadoraIMC(nombre, edad, peso, altura)

    if not imc_calculadora.validar_datos():
        print("Error: los datos deben ser mayores que cero.")
    else:
        imc = imc_calculadora.calcular_imc()
        clasificacion = imc_calculadora.clasificar_imc()  

        print(f"\nNombre: {nombre}")
        print(f"Edad: {edad} años")
        print(f"IMC: {imc:.2f}")
        print(f"Clasificación: {clasificacion}")

except ValueError:
    print("Error: debe ingresar solo números válidos.")

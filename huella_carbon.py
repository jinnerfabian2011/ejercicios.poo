class ReporteEmisiones:
    def __init__(self, nombreEmpresa, consumoEnergia, consumoCombustible, factorEnergia, factorCombustible):
        self.__nombreEmpresa = nombreEmpresa
        self.__consumoEnergia = consumoEnergia
        self.__consumoCombustible = consumoCombustible
        self.__factorEnergia = factorEnergia
        self.__factorCombustible = factorCombustible

    def get_nombreEmpresa(self):
        return self.__nombreEmpresa

    def get_consumoEnergia(self):
        return self.__consumoEnergia

    def get_consumoCombustible(self):
        return self.__consumoCombustible

    def get_factorEnergia(self):
        return self.__factorEnergia

    def get_factorCombustible(self):
        return self.__factorCombustible

    def set_nombreEmpresa(self, nombreEmpresa):
        self.__nombreEmpresa = nombreEmpresa

    def set_consumoEnergia(self, consumoEnergia):
        self.__consumoEnergia = consumoEnergia

    def set_consumoCombustible(self, consumoCombustible):
        self.__consumoCombustible = consumoCombustible

    def set_factorEnergia(self, factorEnergia):
        self.__factorEnergia = factorEnergia

    def set_factorCombustible(self, factorCombustible):
        self.__factorCombustible = factorCombustible

    def calcularEmisionesEnergia(self):
        return self.__consumoEnergia * self.__factorEnergia

    def calcularEmisionesTotales(self):
        emisiones_energia = self.calcularEmisionesEnergia()
        emisiones_combustible = self.__consumoCombustible * self.__factorCombustible
        return emisiones_energia + emisiones_combustible

    def clasificarEmpresa(self, emisiones):
        if emisiones < 10:
            return "Baja emisión"
        elif emisiones <= 50:
            return "Media emisión"
        else:
            return "Alta emisión"

    def mostrarReporte(self):
        emisiones_totales = self.calcularEmisionesTotales()
        clasificacion = self.clasificarEmpresa(emisiones_totales)

        print("\n===== REPORTE DE EMISIONES =====")
        print(f"Empresa: {self.__nombreEmpresa}")
        print(f"Emisiones totales: {emisiones_totales:.2f} toneladas")
        print(f"Clasificación: {clasificacion}")
       

def main():
    print("SISTEMA DE HUELLA DE CARBONO\n")

    nombre = input("Nombre de la empresa: ")
    consumo_energia = float(input("Consumo de energía (kWh): "))
    consumo_combustible = float(input("Consumo de combustible (litros): "))
    factor_energia = float(input("Factor de emisión energía: "))
    factor_combustible = float(input("Factor de emisión combustible: "))

    reporte = ReporteEmisiones(
        nombre,
        consumo_energia,
        consumo_combustible,
        factor_energia,
        factor_combustible
    )

    reporte.mostrarReporte()


if __name__ == "__main__":
    main()

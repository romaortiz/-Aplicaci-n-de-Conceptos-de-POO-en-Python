"""
Sistema de Gestión de Vehículos
Autor: [Rosa María Ortíz Catota]
Fecha: [13/01/2026]

Este programa demuestra los conceptos de Programación Orientada a Objetos:
1. Herencia: Clase base Vehículo y clases derivadas
2. Encapsulación: Uso de atributos privados y métodos getter/setter
3. Polimorfismo: Métodos sobrescritos en clases derivadas
"""


class Vehiculo:
    """
    Clase base que representa un vehículo genérico.
    Demuestra el concepto de encapsulación mediante atributos privados.
    """

    def __init__(self, marca, modelo, año):
        """
        Constructor de la clase Vehiculo.

        Args:
            marca (str): Marca del vehículo
            modelo (str): Modelo del vehículo
            año (int): Año de fabricación del vehículo
        """
        # Atributos encapsulados (privados) usando doble guión bajo
        self.__marca = marca
        self.__modelo = modelo
        self.__año = año
        self.__encendido = False  # Estado privado del vehículo

    # Métodos getter para acceder a los atributos privados
    def get_marca(self):
        """Obtiene la marca del vehículo (getter)."""
        return self.__marca

    def get_modelo(self):
        """Obtiene el modelo del vehículo (getter)."""
        return self.__modelo

    def get_año(self):
        """Obtiene el año del vehículo (getter)."""
        return self.__año

    # Métodos setter para modificar los atributos privados
    def set_marca(self, marca):
        """Establece la marca del vehículo (setter)."""
        if isinstance(marca, str) and marca.strip() != "":
            self.__marca = marca
        else:
            print("Error: La marca debe ser un texto no vacío")

    def set_modelo(self, modelo):
        """Establece el modelo del vehículo (setter)."""
        if isinstance(modelo, str) and modelo.strip() != "":
            self.__modelo = modelo
        else:
            print("Error: El modelo debe ser un texto no vacío")

    # Métodos públicos para controlar el vehículo
    def encender(self):
        """Enciende el vehículo."""
        if not self.__encendido:
            self.__encendido = True
            print(f"{self.__marca} {self.__modelo} ha sido encendido")
        else:
            print(f"{self.__marca} {self.__modelo} ya está encendido")

    def apagar(self):
        """Apaga el vehículo."""
        if self.__encendido:
            self.__encendido = False
            print(f"{self.__marca} {self.__modelo} ha sido apagado")
        else:
            print(f"{self.__marca} {self.__modelo} ya está apagado")

    def obtener_info(self):
        """
        Método que devuelve información del vehículo.
        Este método será sobrescrito en clases derivadas (polimorfismo).

        Returns:
            str: Información del vehículo
        """
        return f"Vehículo: {self.__marca} {self.__modelo} ({self.__año})"

    # Método especial para representación del objeto como string
    def __str__(self):
        """Representación en string del vehículo."""
        return self.obtener_info()


class Coche(Vehiculo):
    """
    Clase derivada que representa un coche.
    Demuestra el concepto de herencia y polimorfismo.
    """

    def __init__(self, marca, modelo, año, num_puertas, tipo_combustible):
        """
        Constructor de la clase Coche.

        Args:
            marca (str): Marca del coche
            modelo (str): Modelo del coche
            año (int): Año de fabricación
            num_puertas (int): Número de puertas
            tipo_combustible (str): Tipo de combustible (gasolina, diésel, eléctrico)
        """
        # Llamada al constructor de la clase base (Vehiculo)
        super().__init__(marca, modelo, año)

        # Atributos específicos de Coche
        self.num_puertas = num_puertas
        self.tipo_combustible = tipo_combustible
        self.__kilometraje = 0  # Atributo privado específico de Coche

    # Método getter para kilometraje
    def get_kilometraje(self):
        """Obtiene el kilometraje del coche."""
        return self.__kilometraje

    # Método setter para kilometraje con validación
    def set_kilometraje(self, km):
        """Establece el kilometraje del coche con validación."""
        if km >= self.__kilometraje:
            self.__kilometraje = km
        else:
            print("Error: El kilometraje no puede ser menor al actual")

    # Sobrescritura del método obtener_info (polimorfismo)
    def obtener_info(self):
        """
        Método sobrescrito que devuelve información específica del coche.
        Demuestra polimorfismo al modificar el comportamiento del método heredado.

        Returns:
            str: Información detallada del coche
        """
        info_base = super().obtener_info()
        return f"{info_base}, Puertas: {self.num_puertas}, Combustible: {self.tipo_combustible}, Kilometraje: {self.__kilometraje} km"

    # Método específico de la clase Coche
    def tocar_bocina(self):
        """Método específico de la clase Coche."""
        print(f"{self.get_marca()} {self.get_modelo()} está tocando la bocina: ¡Beep beep!")


class Motocicleta(Vehiculo):
    """
    Otra clase derivada que representa una motocicleta.
    Demuestra herencia y polimorfismo con diferentes implementaciones.
    """

    def __init__(self, marca, modelo, año, tipo, cilindrada):
        """
        Constructor de la clase Motocicleta.

        Args:
            marca (str): Marca de la motocicleta
            modelo (str): Modelo de la motocicleta
            año (int): Año de fabricación
            tipo (str): Tipo de moto (deportiva, cruiser, touring, etc.)
            cilindrada (int): Cilindrada en cc
        """
        # Llamada al constructor de la clase base
        super().__init__(marca, modelo, año)

        # Atributos específicos de Motocicleta
        self.tipo = tipo
        self.cilindrada = cilindrada

    # Sobrescritura del método obtener_info (polimorfismo)
    def obtener_info(self):
        """
        Método sobrescrito que devuelve información específica de la motocicleta.

        Returns:
            str: Información detallada de la motocicleta
        """
        info_base = super().obtener_info()
        return f"{info_base}, Tipo: {self.tipo}, Cilindrada: {self.cilindrada}cc"

    # Método específico de la clase Motocicleta
    def hacer_caballito(self):
        """Método específico de la clase Motocicleta."""
        print(f"{self.get_marca()} {self.get_modelo()} está haciendo un caballito!")


def mostrar_info_vehiculos(vehiculos):
    """
    Función que demuestra polimorfismo al tratar diferentes tipos de vehículos
    de manera uniforme.

    Args:
        vehiculos (list): Lista de objetos Vehiculo (o sus derivados)
    """
    print("\n" + "=" * 60)
    print("INFORMACIÓN DE TODOS LOS VEHÍCULOS (Demostración de polimorfismo)")
    print("=" * 60)

    for i, vehiculo in enumerate(vehiculos, 1):
        # El mismo método obtener_info() se comporta diferente según el tipo de vehículo
        print(f"{i}. {vehiculo.obtener_info()}")


def main():
    """
    Función principal que demuestra el funcionamiento del programa.
    Crea instancias de las clases y utiliza sus métodos.
    """
    print("=" * 60)
    print("SISTEMA DE GESTIÓN DE VEHÍCULOS - DEMOSTRACIÓN DE POO")
    print("=" * 60)

    # Crear instancias de diferentes vehículos
    print("\n1. CREACIÓN DE INSTANCIAS:")
    print("-" * 40)

    # Instancia de la clase base Vehiculo
    vehiculo_generico = Vehiculo("Genérica", "Modelo X", 2020)
    print(f"Vehículo genérico creado: {vehiculo_generico}")

    # Instancia de la clase derivada Coche
    mi_coche = Coche("Toyota", "Corolla", 2022, 4, "Híbrido")
    mi_coche.set_kilometraje(15000)
    print(f"Coche creado: {mi_coche.get_marca()} {mi_coche.get_modelo()}")

    # Instancia de otra clase derivada Motocicleta
    mi_moto = Motocicleta("Harley-Davidson", "Sportster", 2023, "Cruiser", 1200)
    print(f"Motocicleta creada: {mi_moto.get_marca()} {mi_moto.get_modelo()}")

    # Demostración de encapsulación
    print("\n2. DEMOSTRACIÓN DE ENCAPSULACIÓN:")
    print("-" * 40)

    # Intentar acceder directamente a un atributo privado (generará un error)
    # print(mi_coche.__kilometraje)  # Esto causaría un AttributeError

    # Acceso controlado a través de métodos getter
    print(f"Marca del coche (usando getter): {mi_coche.get_marca()}")
    print(f"Kilometraje del coche (usando getter): {mi_coche.get_kilometraje()} km")

    # Modificación controlada a través de métodos setter
    print("\nIntentando establecer kilometraje inválido...")
    mi_coche.set_kilometraje(10000)  # Intento de establecer un valor menor

    print("\nEstableciendo kilometraje válido...")
    mi_coche.set_kilometraje(18000)
    print(f"Nuevo kilometraje: {mi_coche.get_kilometraje()} km")

    # Demostración de funcionalidad de los vehículos
    print("\n3. FUNCIONALIDAD DE LOS VEHÍCULOS:")
    print("-" * 40)

    # Encender y apagar vehículos
    mi_coche.encender()
    mi_moto.encender()

    # Métodos específicos de cada clase
    mi_coche.tocar_bocina()
    mi_moto.hacer_caballito()

    # Apagar vehículos
    mi_coche.apagar()
    mi_moto.apagar()

    # Demostración de polimorfismo
    print("\n4. DEMOSTRACIÓN DE POLIMORFISMO:")
    print("-" * 40)

    # Crear una lista de diferentes tipos de vehículos
    lista_vehiculos = [
        vehiculo_generico,
        mi_coche,
        mi_moto,
        Coche("Tesla", "Model 3", 2023, 4, "Eléctrico"),
        Motocicleta("Yamaha", "YZF-R1", 2024, "Deportiva", 1000)
    ]

    # Llamar a la función que demuestra polimorfismo
    mostrar_info_vehiculos(lista_vehiculos)

    # Mostrar información individual de cada vehículo
    print("\n5. INFORMACIÓN INDIVIDUAL DE CADA VEHÍCULO:")
    print("-" * 40)

    for i, vehiculo in enumerate(lista_vehiculos, 1):
        print(f"\nVehículo {i}:")
        # El método obtener_info() se comporta diferente según el tipo de objeto
        print(f"  {vehiculo.obtener_info()}")

    print("\n" + "=" * 60)
    print("DEMOSTRACIÓN COMPLETADA EXITOSAMENTE")
    print("=" * 60)


# Punto de entrada del programa
if __name__ == "__main__":
    main()
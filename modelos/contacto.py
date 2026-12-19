
class Contacto:
    def __init__(self, codigo, nombre, telefono, correo,
                 edad, categoria, favorito, frecuencia_mensual):

        self.__codigo = int(codigo)
        self.__nombre = str(nombre).strip()
        self.__telefono = str(telefono).strip()
        self.__correo = str(correo).strip()
        self.__edad = int(edad)
        self.__categoria = str(categoria).strip()
        self.__favorito = bool(favorito)
        self.__frecuencia_mensual = float(frecuencia_mensual)

        if not self.__nombre:
            raise ValueError("El nombre es obligatorio")

        if not self.__telefono.isdigit():
            raise ValueError("El teléfono debe contener números")

        if self.__edad < 0:
            raise ValueError("La edad no puede ser negativa")

        if self.__frecuencia_mensual < 0:
            raise ValueError("La frecuencia no puede ser negativa")

        self.__inicial = self.__nombre[0].upper()

    @property
    def codigo(self):
        return self.__codigo

    @property
    def nombre(self):
        return self.__nombre

    @property
    def telefono(self):
        return self.__telefono

    @property
    def correo(self):
        return self.__correo

    @property
    def edad(self):
        return self.__edad

    @property
    def categoria(self):
        return self.__categoria

    @property
    def favorito(self):
        return self.__favorito

    @property
    def frecuencia_mensual(self):
        return self.__frecuencia_mensual

    @property
    def inicial(self):
        return self.__inicial
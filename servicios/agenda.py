

import json
from pathlib import Path

from modelos.contacto import Contacto


class AgendaTelefonica:
    def __init__(self):
        self.__contactos = []
        self.__categorias = ["Familia", "Trabajo", "Otros"]

        # Ruta del archivo JSON dentro de la carpeta datos
        carpeta_datos = Path(__file__).resolve().parent.parent / "datos"
        carpeta_datos.mkdir(parents=True, exist_ok=True)

        self.__ruta_archivo = carpeta_datos / "contactos.json"

        # Si el archivo no existe, se crea vacío
        if not self.__ruta_archivo.exists():
            self.__guardar_archivo([])

        # Cargar los contactos guardados
        self.__cargar_contactos()

    def __guardar_archivo(self, datos):
        with open(self.__ruta_archivo, "w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, ensure_ascii=False, indent=4)

    def __cargar_contactos(self):
        try:
            with open(self.__ruta_archivo, "r", encoding="utf-8") as archivo:
                datos = json.load(archivo)

            self.__contactos = []

            for dato in datos:
                contacto = Contacto(
                    dato["codigo"],
                    dato["nombre"],
                    dato["telefono"],
                    dato["correo"],
                    dato["edad"],
                    dato["categoria"],
                    dato["favorito"],
                    dato["frecuencia_mensual"]
                )
                self.__contactos.append(contacto)

        except (json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
            raise ValueError(
                "No se pudieron cargar los contactos. "
                "Revisa el contenido de datos/contactos.json."
            ) from error

    def __actualizar_archivo(self):
        datos = []

        for contacto in self.__contactos:
            datos.append({
                "codigo": contacto.codigo,
                "nombre": contacto.nombre,
                "telefono": contacto.telefono,
                "correo": contacto.correo,
                "edad": contacto.edad,
                "categoria": contacto.categoria,
                "favorito": contacto.favorito,
                "frecuencia_mensual": contacto.frecuencia_mensual
            })

        self.__guardar_archivo(datos)

    def registrar_contacto(self, contacto):
        if not isinstance(contacto, Contacto):
            raise TypeError("El dato ingresado no es un contacto válido.")

        for existente in self.__contactos:
            if existente.codigo == contacto.codigo:
                raise ValueError("El código del contacto ya existe.")

            if existente.telefono == contacto.telefono:
                raise ValueError("Este número telefónico ya está registrado.")

        if contacto.categoria not in self.__categorias:
            raise ValueError("La categoría seleccionada no es válida.")

        self.__contactos.append(contacto)

        try:
            self.__actualizar_archivo()
        except OSError as error:
            self.__contactos.remove(contacto)
            raise OSError("No se pudo guardar el contacto en el archivo JSON.") from error

    def listar_contactos(self):
        return self.__contactos.copy()

    def consultar_contacto(self, criterio):
        criterio = criterio.lower().strip()

        return [
            contacto for contacto in self.__contactos
            if criterio in contacto.nombre.lower()
            or criterio in contacto.telefono
        ]

    def generar_matriz(self):
        # Filas: Familia, Trabajo y Otros.
        # Columnas: Favoritos y No favoritos.
        matriz = [
            [0, 0],
            [0, 0],
            [0, 0]
        ]

        for contacto in self.__contactos:
            fila = self.__categorias.index(contacto.categoria)
            columna = 0 if contacto.favorito else 1
            matriz[fila][columna] += 1

        return matriz

    def obtener_categorias(self):
        return self.__categorias.copy()

    def cantidad_contactos(self):
        return len(self.__contactos)

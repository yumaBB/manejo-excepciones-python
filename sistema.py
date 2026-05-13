from abc import ABC, abstractmethod
from datetime import datetime


# logs

def registrar_log(mensaje):

    try:

        with open(
            "logs.txt",
            "a",
            encoding="utf-8"
        ) as archivo:

            fecha = datetime.now()

            archivo.write(
                f"[{fecha}] {mensaje}\n"
            )

    except Exception:
        pass


# errores

class ClienteInvalidoError(Exception):
    pass


class ServicioInvalidoError(Exception):
    pass


class ReservaInvalidaError(Exception):
    pass


class DuracionInvalidaError(Exception):
    pass


class CostoInconsistenteError(Exception):
    pass


# base

class Entidad:

    def describir(self):
        pass

    def validar(self):
        pass


# cliente

class Cliente(Entidad):

    contador = 0

    def __init__(
        self,
        nombre,
        email
    ):

        if not nombre.strip():

            registrar_log(
                "nombre inválido"
            )

            raise ClienteInvalidoError(
                "nombre inválido"
            )

        if "@" not in email:

            registrar_log(
                "email inválido"
            )

            raise ClienteInvalidoError(
                "email inválido"
            )

        Cliente.contador += 1

        self.__id = (
            f"cli-{Cliente.contador}"
        )

        self.__nombre = nombre
        self.__email = email

    @property
    def nombre(self):
        return self.__nombre

    def describir(self):

        return (
            f"{self.__id} | "
            f"{self.__nombre}"
        )

    def validar(self):
        return True

    def __str__(self):
        return self.__nombre


# servicio

class Servicio(ABC):

    def __init__(
        self,
        nombre,
        costo
    ):

        if costo <= 0:

            registrar_log(
                "costo inválido"
            )

            raise ServicioInvalidoError(
                "costo inválido"
            )

        self.nombre = nombre
        self.costo = costo

    @abstractmethod
    def calcular_costo(
        self,
        duracion
    ):
        pass

    def calcular_total(
        self,
        duracion,
        iva=True,
        descuento=0
    ):

        total = self.calcular_costo(
            duracion
        )

        if descuento > 0:
            total *= (1 - descuento)

        if iva:
            total *= 1.19

        return total


# sala

class ReservaSala(Servicio):

    def calcular_costo(
        self,
        duracion
    ):

        if duracion <= 0:

            raise (
                DuracionInvalidaError(
                    "duración inválida"
                )
            )

        return (
            self.costo *
            duracion
        )


# equipo

class AlquilerEquipo(Servicio):

    def calcular_costo(
        self,
        duracion
    ):

        if duracion <= 0:

            raise (
                DuracionInvalidaError(
                    "duración inválida"
                )
            )

        return (
            self.costo *
            duracion +
            5000
        )


# asesoria

class AsesoriaEspecializada(Servicio):

    def calcular_costo(
        self,
        duracion
    ):

        if duracion <= 0:

            raise (
                DuracionInvalidaError(
                    "duración inválida"
                )
            )

        return (
            self.costo *
            duracion *
            1.5
        )


# reserva

class Reserva:

    contador = 0

    def __init__(
        self,
        cliente,
        servicio,
        duracion
    ):

        if duracion <= 0:

            registrar_log(
                "duración inválida"
            )

            raise (
                DuracionInvalidaError(
                    "duración inválida"
                )
            )

        Reserva.contador += 1

        self.id = (
            f"res-{Reserva.contador}"
        )

        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion

        self.estado = "pendiente"
        self.total = 0

    def confirmar(self):

        if self.estado == "cancelada":

            raise (
                ReservaInvalidaError(
                    "reserva cancelada"
                )
            )

        try:

            total = (
                self.servicio.calcular_total(
                    self.duracion
                )
            )

            if total <= 0:

                raise (
                    CostoInconsistenteError(
                        "costo inválido"
                    )
                )

        except Exception as e:

            registrar_log(str(e))

            raise (
                CostoInconsistenteError(
                    "error al confirmar"
                )
            ) from e

        else:

            self.estado = "confirmada"
            self.total = total

            registrar_log(
                f"reserva {self.id} confirmada"
            )

            return total

    def cancelar(self):

        try:

            if self.estado == "cancelada":

                raise (
                    ReservaInvalidaError(
                        "ya cancelada"
                    )
                )

            self.estado = "cancelada"

            registrar_log(
                f"reserva {self.id} cancelada"
            )

        except Exception as e:

            registrar_log(str(e))
            raise

    def __str__(self):

        return (
            f"{self.id} | "
            f"{self.cliente} | "
            f"{self.servicio.nombre} | "
            f"{self.estado} | "
            f"{self.total}"
        )


# sistema

class SistemaFJ:

    def __init__(self):

        self.clientes = []
        self.servicios = []
        self.reservas = []

    def agregar_cliente(
        self,
        cliente
    ):

        self.clientes.append(
            cliente
        )

    def agregar_servicio(
        self,
        servicio
    ):

        self.servicios.append(
            servicio
        )

    def agregar_reserva(
        self,
        reserva
    ):

        self.reservas.append(
            reserva
        )

    def mostrar_reservas(self):

        for r in self.reservas:
            print(r)


# inicio

print("\n=== software fj ===\n")

sistema = SistemaFJ()


# cliente bueno

try:

    c1 = Cliente(
        "ana",
        "ana@gmail.com"
    )

    sistema.agregar_cliente(c1)

    print(
        "cliente registrado"
    )

except Exception as e:
    print(e)


# cliente malo

try:

    c2 = Cliente(
        "",
        "correo malo"
    )

except Exception as e:
    print(e)


# servicios

try:

    s1 = ReservaSala(
        "sala vip",
        20000
    )

    s2 = AlquilerEquipo(
        "equipos",
        5000
    )

    s3 = AsesoriaEspecializada(
        "python",
        10000
    )

    sistema.agregar_servicio(s1)
    sistema.agregar_servicio(s2)
    sistema.agregar_servicio(s3)

    print(
        "servicios registrados"
    )

except Exception as e:
    print(e)


# servicio malo

try:

    s4 = ReservaSala(
        "sala mala",
        -100
    )

except Exception as e:
    print(e)


# reservas

try:

    r1 = Reserva(c1, s1, 2)
    r2 = Reserva(c1, s2, 3)
    r3 = Reserva(c1, s3, 1)

    sistema.agregar_reserva(r1)
    sistema.agregar_reserva(r2)
    sistema.agregar_reserva(r3)

    print(
        "reservas creadas"
    )

except Exception as e:
    print(e)


# reserva mala

try:

    r4 = Reserva(
        c1,
        s1,
        -5
    )

except Exception as e:
    print(e)


# confirmar

try:

    print(r1.confirmar())
    print(r2.confirmar())
    print(r3.confirmar())

except Exception as e:
    print(e)


# cancelar

try:

    r1.cancelar()

    print(
        "estado:",
        r1.estado
    )

except Exception as e:
    print(e)


# cancelar otra vez

try:

    r1.cancelar()

except Exception as e:
    print(e)


# mostrar

print("\nreservas:\n")

sistema.mostrar_reservas()

print("\n=== fin ===\n")
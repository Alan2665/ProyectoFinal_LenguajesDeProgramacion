from repositories.reserva_repository import ReservaRepository

class ReservaService:

    @staticmethod
    def listar():
        return ReservaRepository.listar()

    @staticmethod
    def obtener(id):
        return ReservaRepository.obtener(id)

    @staticmethod
    def crear(data):
        return ReservaRepository.crear(data)

    @staticmethod
    def actualizar(reserva, data):
        return ReservaRepository.actualizar(reserva, data)

    @staticmethod
    def eliminar(reserva):
        return ReservaRepository.eliminar(reserva)
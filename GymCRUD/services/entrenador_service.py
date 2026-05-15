from repositories.entrenador_repository import EntrenadorRepository

class EntrenadorService:

    @staticmethod
    def listar():
        return EntrenadorRepository.listar()

    @staticmethod
    def obtener(id):
        return EntrenadorRepository.obtener(id)

    @staticmethod
    def crear(data):
        return EntrenadorRepository.crear(data)

    @staticmethod
    def actualizar(entrenador, data):
        return EntrenadorRepository.actualizar(entrenador, data)

    @staticmethod
    def eliminar(entrenador):
        return EntrenadorRepository.eliminar(entrenador)
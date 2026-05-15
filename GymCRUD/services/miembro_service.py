from repositories.miembro_repository import MiembroRepository

class MiembroService:

    @staticmethod
    def listar():
        return MiembroRepository.listar()

    @staticmethod
    def obtener(id):
        return MiembroRepository.obtener(id)

    @staticmethod
    def crear(data):
        return MiembroRepository.crear(data)

    @staticmethod
    def actualizar(miembro, data):
        return MiembroRepository.actualizar(miembro, data)

    @staticmethod
    def eliminar(miembro):
        return MiembroRepository.eliminar(miembro)
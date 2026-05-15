from repositories.rutina_repository import RutinaRepository

class RutinaService:

    @staticmethod
    def listar():
        return RutinaRepository.listar()

    @staticmethod
    def obtener(id):
        return RutinaRepository.obtener(id)

    @staticmethod
    def crear(data):
        return RutinaRepository.crear(data)

    @staticmethod
    def actualizar(rutina, data):
        return RutinaRepository.actualizar(rutina, data)

    @staticmethod
    def eliminar(rutina):
        return RutinaRepository.eliminar(rutina)
from database.models import Entrenador
from database import db

class EntrenadorRepository:

    @staticmethod
    def listar():
        return Entrenador.query.all()

    @staticmethod
    def obtener(id):
        return Entrenador.query.get(id)

    @staticmethod
    def crear(data):

        nuevo = Entrenador(
            nombre=data['nombre'],
            especialidad=data['especialidad'],
            telefono=data['telefono']
        )

        db.session.add(nuevo)
        db.session.commit()

        return nuevo

    @staticmethod
    def actualizar(entrenador, data):

        entrenador.nombre = data['nombre']
        entrenador.especialidad = data['especialidad']
        entrenador.telefono = data['telefono']

        db.session.commit()

        return entrenador

    @staticmethod
    def eliminar(entrenador):

        db.session.delete(entrenador)
        db.session.commit()
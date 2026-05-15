from database.models import Rutina
from database import db

class RutinaRepository:

    @staticmethod
    def listar():
        return Rutina.query.all()

    @staticmethod
    def obtener(id):
        return Rutina.query.get(id)

    @staticmethod
    def crear(data):

        nueva = Rutina(
            nombre=data['nombre'],
            descripcion=data['descripcion'],
            miembro_id=data['miembro_id'],
            entrenador_id=data['entrenador_id']
        )

        db.session.add(nueva)
        db.session.commit()

        return nueva

    @staticmethod
    def actualizar(rutina, data):

        rutina.nombre = data['nombre']
        rutina.descripcion = data['descripcion']
        rutina.miembro_id = data['miembro_id']
        rutina.entrenador_id = data['entrenador_id']

        db.session.commit()

        return rutina

    @staticmethod
    def eliminar(rutina):

        db.session.delete(rutina)
        db.session.commit()
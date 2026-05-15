from database.models import Miembro
from database import db

class MiembroRepository:

    @staticmethod
    def listar():
        return Miembro.query.all()

    @staticmethod
    def obtener(id):
        return Miembro.query.get(id)

    @staticmethod
    def crear(data):

        nuevo = Miembro(
            nombre=data['nombre'],
            correo=data['correo'],
            edad=data['edad']
        )

        db.session.add(nuevo)
        db.session.commit()

        return nuevo

    @staticmethod
    def actualizar(miembro, data):

        miembro.nombre = data['nombre']
        miembro.correo = data['correo']
        miembro.edad = data['edad']

        db.session.commit()

        return miembro

    @staticmethod
    def eliminar(miembro):

        db.session.delete(miembro)
        db.session.commit()
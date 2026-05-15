from database.models import Reserva
from database import db

class ReservaRepository:

    @staticmethod
    def listar():
        return Reserva.query.all()

    @staticmethod
    def obtener(id):
        return Reserva.query.get(id)

    @staticmethod
    def crear(data):

        nueva = Reserva(
            fecha=data['fecha'],
            hora=data['hora'],
            miembro_id=data['miembro_id']
        )

        db.session.add(nueva)
        db.session.commit()

        return nueva

    @staticmethod
    def actualizar(reserva, data):

        reserva.fecha = data['fecha']
        reserva.hora = data['hora']
        reserva.miembro_id = data['miembro_id']

        db.session.commit()

        return reserva

    @staticmethod
    def eliminar(reserva):

        db.session.delete(reserva)
        db.session.commit()
from . import db

# =========================
# MIEMBROS
# =========================
class Miembro(db.Model):

    __tablename__ = 'miembros'

    id = db.Column(db.Integer, primary_key=True)

    nombre = db.Column(db.String(100), nullable=False)

    correo = db.Column(db.String(100), nullable=False)

    edad = db.Column(db.Integer, nullable=False)

    def to_dict(self):

        return {
            'id': self.id,
            'nombre': self.nombre,
            'correo': self.correo,
            'edad': self.edad
        }


# =========================
# ENTRENADORES
# =========================
class Entrenador(db.Model):

    __tablename__ = 'entrenadores'

    id = db.Column(db.Integer, primary_key=True)

    nombre = db.Column(db.String(100), nullable=False)

    especialidad = db.Column(db.String(100), nullable=False)

    telefono = db.Column(db.String(20), nullable=False)

    def to_dict(self):

        return {
            'id': self.id,
            'nombre': self.nombre,
            'especialidad': self.especialidad,
            'telefono': self.telefono
        }


# =========================
# RUTINAS
# =========================
class Rutina(db.Model):

    __tablename__ = 'rutinas'

    id = db.Column(db.Integer, primary_key=True)

    nombre = db.Column(db.String(100), nullable=False)

    descripcion = db.Column(db.String(200), nullable=False)

    miembro_id = db.Column(
        db.Integer,
        db.ForeignKey('miembros.id')
    )

    entrenador_id = db.Column(
        db.Integer,
        db.ForeignKey('entrenadores.id')
    )

    def to_dict(self):

        return {
            'id': self.id,
            'nombre': self.nombre,
            'descripcion': self.descripcion,
            'miembro_id': self.miembro_id,
            'entrenador_id': self.entrenador_id
        }


# =========================
# RESERVAS
# =========================
class Reserva(db.Model):

    __tablename__ = 'reservas'

    id = db.Column(db.Integer, primary_key=True)

    fecha = db.Column(db.String(20), nullable=False)

    hora = db.Column(db.String(20), nullable=False)

    miembro_id = db.Column(
        db.Integer,
        db.ForeignKey('miembros.id')
    )

    def to_dict(self):

        return {
            'id': self.id,
            'fecha': self.fecha,
            'hora': self.hora,
            'miembro_id': self.miembro_id
        }
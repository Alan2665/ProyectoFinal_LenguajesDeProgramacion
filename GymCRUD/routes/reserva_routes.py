from flask import Blueprint, request, jsonify

from services.reserva_service import ReservaService

reserva_bp = Blueprint('reserva_bp', __name__)

# GET
@reserva_bp.route('/reservas', methods=['GET'])
def listar():

    reservas = ReservaService.listar()

    return jsonify([r.to_dict() for r in reservas])


# GET ID
@reserva_bp.route('/reservas/<int:id>', methods=['GET'])
def obtener(id):

    reserva = ReservaService.obtener(id)

    if not reserva:

        return jsonify({
            'mensaje': 'No encontrado'
        }), 404

    return jsonify(reserva.to_dict())


# POST
@reserva_bp.route('/reservas', methods=['POST'])
def crear():

    data = request.get_json()

    nueva = ReservaService.crear(data)

    return jsonify(nueva.to_dict()), 201


# PUT
@reserva_bp.route('/reservas/<int:id>', methods=['PUT'])
def actualizar(id):

    reserva = ReservaService.obtener(id)

    if not reserva:

        return jsonify({
            'mensaje': 'No encontrado'
        }), 404

    data = request.get_json()

    actualizada = ReservaService.actualizar(reserva, data)

    return jsonify(actualizada.to_dict())


# DELETE
@reserva_bp.route('/reservas/<int:id>', methods=['DELETE'])
def eliminar(id):

    reserva = ReservaService.obtener(id)

    if not reserva:

        return jsonify({
            'mensaje': 'No encontrado'
        }), 404

    ReservaService.eliminar(reserva)

    return jsonify({
        'mensaje': 'Eliminado'
    })
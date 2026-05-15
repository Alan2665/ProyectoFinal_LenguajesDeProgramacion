from flask import Blueprint, request, jsonify

from services.entrenador_service import EntrenadorService

entrenador_bp = Blueprint('entrenador_bp', __name__)

# GET
@entrenador_bp.route('/entrenadores', methods=['GET'])
def listar():

    entrenadores = EntrenadorService.listar()

    return jsonify([e.to_dict() for e in entrenadores])


# GET POR ID
@entrenador_bp.route('/entrenadores/<int:id>', methods=['GET'])
def obtener(id):

    entrenador = EntrenadorService.obtener(id)

    if not entrenador:

        return jsonify({
            'mensaje': 'No encontrado'
        }), 404

    return jsonify(entrenador.to_dict())


# POST
@entrenador_bp.route('/entrenadores', methods=['POST'])
def crear():

    data = request.get_json()

    nuevo = EntrenadorService.crear(data)

    return jsonify(nuevo.to_dict()), 201


# PUT
@entrenador_bp.route('/entrenadores/<int:id>', methods=['PUT'])
def actualizar(id):

    entrenador = EntrenadorService.obtener(id)

    if not entrenador:

        return jsonify({
            'mensaje': 'No encontrado'
        }), 404

    data = request.get_json()

    actualizado = EntrenadorService.actualizar(entrenador, data)

    return jsonify(actualizado.to_dict())


# DELETE
@entrenador_bp.route('/entrenadores/<int:id>', methods=['DELETE'])
def eliminar(id):

    entrenador = EntrenadorService.obtener(id)

    if not entrenador:

        return jsonify({
            'mensaje': 'No encontrado'
        }), 404

    EntrenadorService.eliminar(entrenador)

    return jsonify({
        'mensaje': 'Eliminado'
    })
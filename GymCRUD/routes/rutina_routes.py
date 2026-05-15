from flask import Blueprint, request, jsonify

from services.rutina_service import RutinaService

rutina_bp = Blueprint('rutina_bp', __name__)

# GET
@rutina_bp.route('/rutinas', methods=['GET'])
def listar():

    rutinas = RutinaService.listar()

    return jsonify([r.to_dict() for r in rutinas])


# GET ID
@rutina_bp.route('/rutinas/<int:id>', methods=['GET'])
def obtener(id):

    rutina = RutinaService.obtener(id)

    if not rutina:

        return jsonify({
            'mensaje': 'No encontrado'
        }), 404

    return jsonify(rutina.to_dict())


# POST
@rutina_bp.route('/rutinas', methods=['POST'])
def crear():

    data = request.get_json()

    nueva = RutinaService.crear(data)

    return jsonify(nueva.to_dict()), 201


# PUT
@rutina_bp.route('/rutinas/<int:id>', methods=['PUT'])
def actualizar(id):

    rutina = RutinaService.obtener(id)

    if not rutina:

        return jsonify({
            'mensaje': 'No encontrado'
        }), 404

    data = request.get_json()

    actualizada = RutinaService.actualizar(rutina, data)

    return jsonify(actualizada.to_dict())


# DELETE
@rutina_bp.route('/rutinas/<int:id>', methods=['DELETE'])
def eliminar(id):

    rutina = RutinaService.obtener(id)

    if not rutina:

        return jsonify({
            'mensaje': 'No encontrado'
        }), 404

    RutinaService.eliminar(rutina)

    return jsonify({
        'mensaje': 'Eliminado'
    })
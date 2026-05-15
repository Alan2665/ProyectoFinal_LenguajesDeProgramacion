from flask import Blueprint, request, jsonify

from services.miembro_service import MiembroService

miembro_bp = Blueprint('miembro_bp', __name__)

# GET
@miembro_bp.route('/miembros', methods=['GET'])
def listar():

    miembros = MiembroService.listar()

    return jsonify([m.to_dict() for m in miembros])


# GET POR ID
@miembro_bp.route('/miembros/<int:id>', methods=['GET'])
def obtener(id):

    miembro = MiembroService.obtener(id)

    if not miembro:

        return jsonify({
            'mensaje': 'No encontrado'
        }), 404

    return jsonify(miembro.to_dict())


# POST
@miembro_bp.route('/miembros', methods=['POST'])
def crear():

    data = request.get_json()

    nuevo = MiembroService.crear(data)

    return jsonify(nuevo.to_dict()), 201


# PUT
@miembro_bp.route('/miembros/<int:id>', methods=['PUT'])
def actualizar(id):

    miembro = MiembroService.obtener(id)

    if not miembro:

        return jsonify({
            'mensaje': 'No encontrado'
        }), 404

    data = request.get_json()

    actualizado = MiembroService.actualizar(miembro, data)

    return jsonify(actualizado.to_dict())


# DELETE
@miembro_bp.route('/miembros/<int:id>', methods=['DELETE'])
def eliminar(id):

    miembro = MiembroService.obtener(id)

    if not miembro:

        return jsonify({
            'mensaje': 'No encontrado'
        }), 404

    MiembroService.eliminar(miembro)

    return jsonify({
        'mensaje': 'Eliminado'
    })
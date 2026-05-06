from flask import Blueprint, request, jsonify
from ..extensions import db
from ..models.product import Product
from ..schemas.product import product_schema, products_schema
from marshmallow import ValidationError
from sqlalchemy.exc import SQLAlchemyError

products_bp = Blueprint("products", __name__)


@products_bp.route("/productos", methods=["GET"])
def get_products():
    """
    Listar todos los productos
    ---
    tags:
      - Productos
    summary: Obtiene la lista completa de productos
    responses:
      200:
        description: Lista de productos obtenida exitosamente
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
                example: 1
              nombre:
                type: string
                example: Laptop Gaming
              descripcion:
                type: string
                example: Laptop de alto rendimiento para gaming
              precio:
                type: string
                example: "1299.99"
              stock:
                type: integer
                example: 10
      500:
        description: Error interno del servidor
    """
    try:
        productos = Product.query.all()
        return jsonify(products_schema.dump(productos)), 200
    except SQLAlchemyError as e:
        return jsonify({"error": "Error al obtener productos", "detalle": str(e)}), 500


@products_bp.route("/productos/<int:id>", methods=["GET"])
def get_product(id):
    """
    Obtener un producto por ID
    ---
    tags:
      - Productos
    summary: Retorna un producto específico por su ID
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: ID del producto
        example: 1
    responses:
      200:
        description: Producto encontrado
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            nombre:
              type: string
              example: Laptop Gaming
            descripcion:
              type: string
              example: Laptop de alto rendimiento para gaming
            precio:
              type: string
              example: "1299.99"
            stock:
              type: integer
              example: 10
      404:
        description: Producto no encontrado
    """
    producto = db.session.get(Product, id)
    if not producto:
        return jsonify({"error": f"Producto con id {id} no encontrado"}), 404
    return jsonify(product_schema.dump(producto)), 200


@products_bp.route("/productos", methods=["POST"])
def create_product():
    """
    Crear un nuevo producto
    ---
    tags:
      - Productos
    summary: Crea un nuevo producto en la base de datos
    consumes:
      - application/json
    parameters:
      - in: body
        name: body
        required: true
        description: Datos del producto a crear
        schema:
          type: object
          required:
            - nombre
            - precio
            - stock
          properties:
            nombre:
              type: string
              example: Laptop Gaming
            descripcion:
              type: string
              example: Laptop de alto rendimiento para gaming
            precio:
              type: number
              format: float
              example: 1299.99
            stock:
              type: integer
              example: 10
    responses:
      201:
        description: Producto creado exitosamente
      400:
        description: Datos de entrada inválidos
      500:
        description: Error interno del servidor
    """
    data = request.get_json()
    if not data:
        return jsonify({"error": "El cuerpo de la solicitud debe ser JSON"}), 400

    try:
        nuevo_producto = product_schema.load(data, session=db.session)
    except ValidationError as e:
        return jsonify({"error": "Datos inválidos", "detalle": e.messages}), 400

    try:
        db.session.add(nuevo_producto)
        db.session.commit()
        return jsonify(product_schema.dump(nuevo_producto)), 201
    except SQLAlchemyError as e:
        db.session.rollback()
        return jsonify({"error": "Error al crear el producto", "detalle": str(e)}), 500


@products_bp.route("/productos/<int:id>", methods=["PUT"])
def update_product(id):
    """
    Actualizar un producto existente
    ---
    tags:
      - Productos
    summary: Actualiza todos los campos de un producto por su ID
    consumes:
      - application/json
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: ID del producto a actualizar
        example: 1
      - in: body
        name: body
        required: true
        description: Nuevos datos del producto
        schema:
          type: object
          required:
            - nombre
            - precio
            - stock
          properties:
            nombre:
              type: string
              example: Laptop Gaming Pro
            descripcion:
              type: string
              example: Laptop profesional actualizada
            precio:
              type: number
              format: float
              example: 1499.99
            stock:
              type: integer
              example: 5
    responses:
      200:
        description: Producto actualizado exitosamente
      400:
        description: Datos de entrada inválidos
      404:
        description: Producto no encontrado
      500:
        description: Error interno del servidor
    """
    producto = db.session.get(Product, id)
    if not producto:
        return jsonify({"error": f"Producto con id {id} no encontrado"}), 404

    data = request.get_json()
    if not data:
        return jsonify({"error": "El cuerpo de la solicitud debe ser JSON"}), 400

    try:
        producto_actualizado = product_schema.load(
            data, instance=producto, session=db.session, partial=False
        )
    except ValidationError as e:
        return jsonify({"error": "Datos inválidos", "detalle": e.messages}), 400

    try:
        db.session.commit()
        return jsonify(product_schema.dump(producto_actualizado)), 200
    except SQLAlchemyError as e:
        db.session.rollback()
        return jsonify({"error": "Error al actualizar el producto", "detalle": str(e)}), 500


@products_bp.route("/productos/<int:id>", methods=["PATCH"])
def partial_update_product(id):
    """
    Actualización parcial de un producto
    ---
    tags:
      - Productos
    summary: Actualiza uno o más campos de un producto por su ID
    consumes:
      - application/json
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: ID del producto a actualizar
        example: 1
      - in: body
        name: body
        required: true
        description: Campos a actualizar (enviar solo los que cambian)
        schema:
          type: object
          properties:
            nombre:
              type: string
              example: Laptop Gaming Pro
            descripcion:
              type: string
              example: Nueva descripción
            precio:
              type: number
              format: float
              example: 999.99
            stock:
              type: integer
              example: 20
    responses:
      200:
        description: Producto actualizado parcialmente
      400:
        description: Datos de entrada inválidos
      404:
        description: Producto no encontrado
      500:
        description: Error interno del servidor
    """
    producto = db.session.get(Product, id)
    if not producto:
        return jsonify({"error": f"Producto con id {id} no encontrado"}), 404

    data = request.get_json()
    if not data:
        return jsonify({"error": "El cuerpo de la solicitud debe ser JSON"}), 400

    try:
        producto_actualizado = product_schema.load(
            data, instance=producto, session=db.session, partial=True
        )
    except ValidationError as e:
        return jsonify({"error": "Datos inválidos", "detalle": e.messages}), 400

    try:
        db.session.commit()
        return jsonify(product_schema.dump(producto_actualizado)), 200
    except SQLAlchemyError as e:
        db.session.rollback()
        return jsonify({"error": "Error al actualizar el producto", "detalle": str(e)}), 500


@products_bp.route("/productos/<int:id>", methods=["DELETE"])
def delete_product(id):
    """
    Eliminar un producto
    ---
    tags:
      - Productos
    summary: Elimina un producto de la base de datos por su ID
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: ID del producto a eliminar
        example: 1
    responses:
      200:
        description: Producto eliminado exitosamente
        schema:
          type: object
          properties:
            mensaje:
              type: string
              example: Producto con id 1 eliminado correctamente
      404:
        description: Producto no encontrado
      500:
        description: Error interno del servidor
    """
    producto = db.session.get(Product, id)
    if not producto:
        return jsonify({"error": f"Producto con id {id} no encontrado"}), 404

    try:
        db.session.delete(producto)
        db.session.commit()
        return jsonify({"mensaje": f"Producto con id {id} eliminado correctamente"}), 200
    except SQLAlchemyError as e:
        db.session.rollback()
        return jsonify({"error": "Error al eliminar el producto", "detalle": str(e)}), 500

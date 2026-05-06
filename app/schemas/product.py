from ..extensions import ma
from ..models.product import Product
from marshmallow import fields, validate


class ProductSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Product
        load_instance = True
        include_fk = True

    precio = fields.Decimal(as_string=True, validate=validate.Range(min=0))
    stock = fields.Integer(validate=validate.Range(min=0))


product_schema = ProductSchema()
products_schema = ProductSchema(many=True)

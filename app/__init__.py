from flask import Flask
from .config import Config
from .extensions import db, ma
from flasgger import Swagger

SWAGGER_CONFIG = {
    "headers": [],
    "specs": [
        {
            "endpoint": "apispec",
            "route": "/apispec.json",
            "rule_filter": lambda rule: True,
            "model_filter": lambda tag: True,
        }
    ],
    "static_url_path": "/flasgger_static",
    "swagger_ui": True,
    "specs_route": "/docs/",
    "info": {
        "title": "Productos API",
        "description": "API REST para gestión de productos con operaciones CRUD",
        "version": "1.0.0",
        "contact": {
            "name": "API Support",
            "email": "support@example.com",
        },
    },
    "securityDefinitions": {},
}


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    ma.init_app(app)
    Swagger(app, config=SWAGGER_CONFIG, merge=True)

    from .routes.products import products_bp
    app.register_blueprint(products_bp, url_prefix="/api")

    with app.app_context():
        db.create_all()

    return app

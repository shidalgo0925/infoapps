import os
from flask import Flask
from .extensions import db, migrate, jwt, cors
from .config import load_config
from .routes import register_blueprints


def create_app() -> Flask:
    app = Flask(__name__)

    load_config(app)

    db.init_app(app)
    migrate.init_app(app, db)
    cors.init_app(app)
    jwt.init_app(app)

    register_blueprints(app)

    return app

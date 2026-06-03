import os

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import CSRFProtect

from config import config

db = SQLAlchemy()
csrf = CSRFProtect()


def create_app(config_name=None):
    app = Flask(__name__)
    config_name = config_name or os.environ.get('FLASK_CONFIG') or 'default'
    app.config.from_object(config[config_name])

    db.init_app(app)
    csrf.init_app(app)

    from app.routes.main import main_bp
    from app.routes.rental_management import rental_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(rental_bp, url_prefix='/rentals')

    config[config_name].init_app(app)
    return app

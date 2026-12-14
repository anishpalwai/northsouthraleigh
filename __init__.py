from flask import Flask
from app.config import Config
from app.extensions import db, login_manager
from app.models import User
from app.services.seeder import DatabaseSeeder
from app.blueprints.public.routes import public_bp

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    app.register_blueprint(public_bp)

    with app.app_context():
        db.create_all()
        DatabaseSeeder.run()

    return app

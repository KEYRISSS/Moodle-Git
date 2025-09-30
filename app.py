from flask import Flask, render_template
from config import Config
from extensions import db, migrate
from routes.socios import socios_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Inicializar extensiones
    db.init_app(app)
    migrate.init_app(app, db)

    # Registrar blueprints
    app.register_blueprint(socios_bp, url_prefix="/socios")

    # Ruta principal (index)
    @app.route("/")
    def index():
        return render_template("index.html")

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
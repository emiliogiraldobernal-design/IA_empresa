from flask import Blueprint, render_template

# Importar submódulos
from inventarios.productos.routes import productos_bp
from inventarios.categorias.routes import categorias_bp
from inventarios.movimientos.routes import movimientos_bp
from inventarios.bodegas.routes import bodegas_bp
from inventarios.proveedores.routes import proveedores_bp


# Blueprint principal de inventarios
inventarios_bp = Blueprint(
    "inventarios",
    __name__,
    template_folder="../templates"
)

# Registrar los sub-blueprints dentro de /inventarios
inventarios_bp.register_blueprint(productos_bp, url_prefix="/productos")
inventarios_bp.register_blueprint(categorias_bp, url_prefix="/categorias")
inventarios_bp.register_blueprint(movimientos_bp, url_prefix="/movimientos")
inventarios_bp.register_blueprint(bodegas_bp, url_prefix="/bodegas")
inventarios_bp.register_blueprint(proveedores_bp, url_prefix="/proveedores")


# Ruta raíz de inventarios
@inventarios_bp.route("/")
def index():
    return render_template("inventarios/index.html")

from flask import Blueprint, render_template

facturacion_bp = Blueprint("facturacion", __name__, url_prefix="/facturacion")

@facturacion_bp.route("/", methods=["GET"], endpoint="index")
def listar_facturas():
    facturas = []
    try:
        # ejemplo: facturas = Factura.query.order_by(Factura.fecha.desc()).all()
        pass
    except Exception:
        pass
    return render_template("facturacion.html", facturas=facturas)

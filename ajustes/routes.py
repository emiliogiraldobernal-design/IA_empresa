from flask import Blueprint, render_template, request, redirect, url_for, flash

ajustes_bp = Blueprint("ajustes", __name__, url_prefix="/ajustes")

# cache/servicio de ajustes como ya tengas en tu lógica
ajustes_cache = {}

@ajustes_bp.route("/", methods=["GET", "POST"], endpoint="index")
def vista_ajustes():
    if request.method == "POST":
        # ... tu lógica existente para guardar ajustes ...
        flash("Ajustes guardados", "success")
        return redirect(url_for("ajustes.index"))
    return render_template("ajustes.html", ajustes=ajustes_cache)

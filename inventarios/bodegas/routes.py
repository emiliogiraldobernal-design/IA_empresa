from flask import Blueprint, render_template, request, redirect, url_for, flash
from sqlalchemy.exc import SQLAlchemyError
from core.db import db
from inventarios.bodegas.module import Bodega

bodegas_bp = Blueprint(
    "bodegas",
    __name__,
    template_folder="../../templates"
)

@bodegas_bp.route("/", methods=["GET"])
def listar():
    try:
        bodegas = Bodega.query.order_by(Bodega.nombre.asc()).all()
    except SQLAlchemyError as e:
        db.session.rollback()
        flash(f"Error cargando bodegas: {str(e)}", "danger")
        bodegas = []
    return render_template("bodegas/listar.html", bodegas=bodegas)

@bodegas_bp.route("/crear", methods=["GET", "POST"])
def crear():
    if request.method == "POST":
        nombre = request.form.get("nombre")
        ubicacion = request.form.get("ubicacion")

        if not nombre:
            flash("El nombre es obligatorio", "warning")
            return redirect(url_for("bodegas.crear"))

        try:
            bod = Bodega(nombre=nombre, ubicacion=ubicacion)
            db.session.add(bod)
            db.session.commit()
            flash("Bodega creada con éxito", "success")
            return redirect(url_for("bodegas.listar"))
        except SQLAlchemyError as e:
            db.session.rollback()
            flash(f"Error creando bodega: {str(e)}", "danger")

    return render_template("bodegas/form.html")

@bodegas_bp.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    bod = Bodega.query.get_or_404(id)

    if request.method == "POST":
        bod.nombre = request.form.get("nombre")
        bod.ubicacion = request.form.get("ubicacion")

        try:
            db.session.commit()
            flash("Bodega actualizada", "success")
            return redirect(url_for("bodegas.listar"))
        except SQLAlchemyError as e:
            db.session.rollback()
            flash(f"Error actualizando bodega: {str(e)}", "danger")

    return render_template("bodegas/form.html", bodega=bod)

@bodegas_bp.route("/eliminar/<int:id>", methods=["POST"])
def eliminar(id):
    bod = Bodega.query.get_or_404(id)
    try:
        db.session.delete(bod)
        db.session.commit()
        flash("Bodega eliminada", "success")
    except SQLAlchemyError as e:
        db.session.rollback()
        flash(f"Error eliminando bodega: {str(e)}", "danger")
    return redirect(url_for("bodegas.listar"))

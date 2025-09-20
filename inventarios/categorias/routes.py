from flask import Blueprint, render_template, request, redirect, url_for, flash
from sqlalchemy.exc import SQLAlchemyError
from core.db import db
from inventarios.categorias.module import Categoria

categorias_bp = Blueprint(
    "categorias",
    __name__,
    template_folder="../../templates"
)

@categorias_bp.route("/", methods=["GET"])
def listar():
    try:
        categorias = Categoria.query.order_by(Categoria.nombre.asc()).all()
    except SQLAlchemyError as e:
        db.session.rollback()
        flash(f"Error cargando categorías: {str(e)}", "danger")
        categorias = []
    return render_template("categorias/listar.html", categorias=categorias)

@categorias_bp.route("/crear", methods=["GET", "POST"])
def crear():
    if request.method == "POST":
        nombre = request.form.get("nombre")
        descripcion = request.form.get("descripcion")

        if not nombre:
            flash("El nombre es obligatorio", "warning")
            return redirect(url_for("categorias.crear"))

        try:
            cat = Categoria(nombre=nombre, descripcion=descripcion)
            db.session.add(cat)
            db.session.commit()
            flash("Categoría creada con éxito", "success")
            return redirect(url_for("categorias.listar"))
        except SQLAlchemyError as e:
            db.session.rollback()
            flash(f"Error creando categoría: {str(e)}", "danger")

    return render_template("categorias/form.html")

@categorias_bp.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    cat = Categoria.query.get_or_404(id)

    if request.method == "POST":
        cat.nombre = request.form.get("nombre")
        cat.descripcion = request.form.get("descripcion")

        try:
            db.session.commit()
            flash("Categoría actualizada", "success")
            return redirect(url_for("categorias.listar"))
        except SQLAlchemyError as e:
            db.session.rollback()
            flash(f"Error actualizando categoría: {str(e)}", "danger")

    return render_template("categorias/form.html", categoria=cat)

@categorias_bp.route("/eliminar/<int:id>", methods=["POST"])
def eliminar(id):
    cat = Categoria.query.get_or_404(id)
    try:
        db.session.delete(cat)
        db.session.commit()
        flash("Categoría eliminada", "success")
    except SQLAlchemyError as e:
        db.session.rollback()
        flash(f"Error eliminando categoría: {str(e)}", "danger")
    return redirect(url_for("categorias.listar"))

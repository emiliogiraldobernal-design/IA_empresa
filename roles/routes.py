from flask import Blueprint, render_template, request, redirect, url_for, flash
from core.db import db
from sqlalchemy.exc import SQLAlchemyError
from roles.models import Rol  # Asegúrate que exista roles/models.py

roles_bp = Blueprint("roles", __name__, template_folder="../templates")

# Listar roles
@roles_bp.route("/", methods=["GET"])
def listar():
    try:
        roles = Rol.query.all()
    except SQLAlchemyError as e:
        flash(f"Error cargando roles: {str(e)}", "danger")
        roles = []
    return render_template("roles.html", roles=roles)

# Crear rol
@roles_bp.route("/crear", methods=["GET", "POST"])
def crear():
    if request.method == "POST":
        nombre = request.form.get("nombre")
        descripcion = request.form.get("descripcion")

        if not nombre:
            flash("El nombre del rol es obligatorio", "warning")
            return redirect(url_for("roles.crear"))

        try:
            nuevo_rol = Rol(nombre=nombre, descripcion=descripcion)
            db.session.add(nuevo_rol)
            db.session.commit()
            flash("Rol creado con éxito", "success")
            return redirect(url_for("roles.listar"))
        except SQLAlchemyError as e:
            db.session.rollback()
            flash(f"Error creando rol: {str(e)}", "danger")

    return render_template("roles_form.html")

# Editar rol
@roles_bp.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    rol = Rol.query.get_or_404(id)

    if request.method == "POST":
        rol.nombre = request.form.get("nombre")
        rol.descripcion = request.form.get("descripcion")
        try:
            db.session.commit()
            flash("Rol actualizado con éxito", "success")
            return redirect(url_for("roles.listar"))
        except SQLAlchemyError as e:
            db.session.rollback()
            flash(f"Error actualizando rol: {str(e)}", "danger")

    return render_template("roles_form.html", rol=rol)

# Eliminar rol
@roles_bp.route("/eliminar/<int:id>", methods=["POST"])
def eliminar(id):
    rol = Rol.query.get_or_404(id)
    try:
        db.session.delete(rol)
        db.session.commit()
        flash("Rol eliminado con éxito", "success")
    except SQLAlchemyError as e:
        db.session.rollback()
        flash(f"Error eliminando rol: {str(e)}", "danger")

    return redirect(url_for("roles.listar"))

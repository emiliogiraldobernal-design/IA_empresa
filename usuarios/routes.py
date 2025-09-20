from flask import Blueprint, render_template, request, redirect, url_for, flash
from core.db import db
from sqlalchemy.exc import SQLAlchemyError
from usuarios.models import Usuario  # Asegúrate que exista usuarios/models.py

usuarios_bp = Blueprint("usuarios", __name__, template_folder="../templates")

# Listar usuarios
@usuarios_bp.route("/", methods=["GET"])
def listar():
    try:
        usuarios = Usuario.query.all()
    except SQLAlchemyError as e:
        flash(f"Error cargando usuarios: {str(e)}", "danger")
        usuarios = []
    return render_template("usuarios.html", usuarios=usuarios)

# Crear usuario
@usuarios_bp.route("/crear", methods=["GET", "POST"])
def crear():
    if request.method == "POST":
        nombre = request.form.get("nombre")
        email = request.form.get("email")
        if not nombre or not email:
            flash("Todos los campos son obligatorios", "warning")
            return redirect(url_for("usuarios.crear"))
        try:
            nuevo_usuario = Usuario(nombre=nombre, email=email)
            db.session.add(nuevo_usuario)
            db.session.commit()
            flash("Usuario creado con éxito", "success")
            return redirect(url_for("usuarios.listar"))
        except SQLAlchemyError as e:
            db.session.rollback()
            flash(f"Error creando usuario: {str(e)}", "danger")
    return render_template("usuarios_form.html")

# Editar usuario
@usuarios_bp.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    usuario = Usuario.query.get_or_404(id)
    if request.method == "POST":
        usuario.nombre = request.form.get("nombre")
        usuario.email = request.form.get("email")
        try:
            db.session.commit()
            flash("Usuario actualizado", "success")
            return redirect(url_for("usuarios.listar"))
        except SQLAlchemyError as e:
            db.session.rollback()
            flash(f"Error actualizando usuario: {str(e)}", "danger")
    return render_template("usuarios_form.html", usuario=usuario)

# Eliminar usuario
@usuarios_bp.route("/eliminar/<int:id>", methods=["POST"])
def eliminar(id):
    usuario = Usuario.query.get_or_404(id)
    try:
        db.session.delete(usuario)
        db.session.commit()
        flash("Usuario eliminado", "success")
    except SQLAlchemyError as e:
        db.session.rollback()
        flash(f"Error eliminando usuario: {str(e)}", "danger")
    return redirect(url_for("usuarios.listar"))

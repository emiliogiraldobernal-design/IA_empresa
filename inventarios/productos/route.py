from flask import Blueprint, render_template, request, redirect, url_for, flash
from sqlalchemy.exc import SQLAlchemyError
from core.db import db
from inventarios.productos.module import Producto  # ✅ Import corregido

productos_bp = Blueprint(
    "productos",
    __name__,
    template_folder="../../templates"
)


# 📌 Listar productos
@productos_bp.route("/", methods=["GET"])
def listar():
    try:
        productos = Producto.query.all()
    except SQLAlchemyError as e:
        db.session.rollback()
        flash(f"Error cargando productos: {str(e)}", "danger")
        productos = []
    return render_template("productos/listar.html", productos=productos)


# 📌 Crear producto
@productos_bp.route("/crear", methods=["GET", "POST"])
def crear():
    if request.method == "POST":
        nombre = request.form.get("nombre")
        precio = request.form.get("precio")
        stock = request.form.get("stock")

        if not nombre or not precio or not stock:
            flash("Todos los campos son obligatorios", "warning")
            return redirect(url_for("productos.crear"))

        try:
            nuevo_producto = Producto(
                nombre=nombre,
                precio=float(precio),
                stock=int(stock)
            )
            db.session.add(nuevo_producto)
            db.session.commit()
            flash("Producto creado con éxito ✅", "success")
            return redirect(url_for("productos.listar"))
        except SQLAlchemyError as e:
            db.session.rollback()
            flash(f"Error creando producto: {str(e)}", "danger")

    return render_template("productos/form.html")


# 📌 Editar producto
@productos_bp.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    producto = Producto.query.get_or_404(id)

    if request.method == "POST":
        producto.nombre = request.form.get("nombre")
        producto.precio = request.form.get("precio")
        producto.stock = request.form.get("stock")

        try:
            db.session.commit()
            flash("Producto actualizado ✏️", "success")
            return redirect(url_for("productos.listar"))
        except SQLAlchemyError as e:
            db.session.rollback()
            flash(f"Error actualizando producto: {str(e)}", "danger")

    return render_template("productos/form.html", producto=producto)


# 📌 Eliminar producto
@productos_bp.route("/eliminar/<int:id>", methods=["POST"])
def eliminar(id):
    producto = Producto.query.get_or_404(id)

    try:
        db.session.delete(producto)
        db.session.commit()
        flash("Producto eliminado 🗑️", "success")
    except SQLAlchemyError as e:
        db.session.rollback()
        flash(f"Error eliminando producto: {str(e)}", "danger")

    return redirect(url_for("productos.listar"))

from flask import Blueprint, render_template, request, redirect, url_for, flash
from sqlalchemy.exc import SQLAlchemyError
from core.db import db
from inventarios.movimientos.module import Movimiento
from inventarios.productos.module import Producto  # para el selector de productos

movimientos_bp = Blueprint(
    "movimientos",
    __name__,
    template_folder="../../templates"
)

@movimientos_bp.route("/", methods=["GET"])
def listar():
    try:
        movimientos = (db.session.query(Movimiento)
                       .order_by(Movimiento.fecha.desc())
                       .all())
        productos_map = {p.id: p.nombre for p in Producto.query.all()}
    except SQLAlchemyError as e:
        db.session.rollback()
        flash(f"Error cargando movimientos: {str(e)}", "danger")
        movimientos = []
        productos_map = {}
    return render_template("movimientos/listar.html",
                           movimientos=movimientos,
                           productos_map=productos_map)

@movimientos_bp.route("/crear", methods=["GET", "POST"])
def crear():
    productos = Producto.query.order_by(Producto.nombre.asc()).all()

    if request.method == "POST":
        producto_id = request.form.get("producto_id")
        tipo = request.form.get("tipo")          # "entrada" o "salida"
        cantidad = request.form.get("cantidad")

        if not producto_id or not tipo or not cantidad:
            flash("Todos los campos son obligatorios", "warning")
            return redirect(url_for("movimientos.crear"))

        if tipo not in ("entrada", "salida"):
            flash("Tipo de movimiento inválido", "warning")
            return redirect(url_for("movimientos.crear"))

        try:
            cantidad = int(cantidad)
            if cantidad <= 0:
                raise ValueError("La cantidad debe ser positiva")
        except ValueError:
            flash("Cantidad inválida", "warning")
            return redirect(url_for("movimientos.crear"))

        # Crear movimiento
        try:
            mov = Movimiento(
                producto_id=int(producto_id),
                tipo=tipo,
                cantidad=cantidad
            )
            db.session.add(mov)

            # Actualizar stock del producto
            prod = Producto.query.get_or_404(int(producto_id))
            if tipo == "entrada":
                prod.stock = (prod.stock or 0) + cantidad
            else:
                nuevo_stock = (prod.stock or 0) - cantidad
                if nuevo_stock < 0:
                    flash("Stock insuficiente para salida", "warning")
                    db.session.rollback()
                    return redirect(url_for("movimientos.crear"))
                prod.stock = nuevo_stock

            db.session.commit()
            flash("Movimiento registrado", "success")
            return redirect(url_for("movimientos.listar"))
        except SQLAlchemyError as e:
            db.session.rollback()
            flash(f"Error creando movimiento: {str(e)}", "danger")

    return render_template("movimientos/form.html", productos=productos)

@movimientos_bp.route("/eliminar/<int:id>", methods=["POST"])
def eliminar(id):
    mov = Movimiento.query.get_or_404(id)
    try:
        # Revertir el stock al eliminar el movimiento
        prod = Producto.query.get(mov.producto_id)
        if prod:
            if mov.tipo == "entrada":
                prod.stock = max((prod.stock or 0) - mov.cantidad, 0)
            else:
                prod.stock = (prod.stock or 0) + mov.cantidad

        db.session.delete(mov)
        db.session.commit()
        flash("Movimiento eliminado", "success")
    except SQLAlchemyError as e:
        db.session.rollback()
        flash(f"Error eliminando movimiento: {str(e)}", "danger")
    return redirect(url_for("movimientos.listar"))

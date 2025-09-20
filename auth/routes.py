from flask import Blueprint, request, jsonify, render_template, redirect, url_for, session, flash
from werkzeug.security import check_password_hash, generate_password_hash
from core.db import mysql

auth_bp = Blueprint("auth", __name__, template_folder="../templates")

# GET /auth/login  (render)  |  POST /auth/login (procesa)
@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html")

    email = request.form.get("email", "").strip()
    password = request.form.get("password", "")
    if not email or not password:
        flash("Email y contraseña son obligatorios", "danger")
        return redirect(url_for("auth.login"))

    cur = mysql.connection.cursor()
    cur.execute("SELECT id, nombre, email, password, rol_id FROM usuarios WHERE email=%s", (email,))
    user = cur.fetchone()
    cur.close()

    if not user or not check_password_hash(user["password"], password):
        flash("Credenciales inválidas", "danger")
        return redirect(url_for("auth.login"))

    session["user_id"] = user["id"]
    session["user_name"] = user["nombre"]
    session["rol_id"] = user["rol_id"]
    flash("Bienvenido, " + user["nombre"], "success")
    return redirect(url_for("usuarios.listar_usuarios"))

@auth_bp.route("/logout")
def logout():
    session.clear()
    flash("Sesión cerrada", "info")
    return redirect(url_for("auth.login"))

# Registro opcional vía JSON (API)
@auth_bp.route("/api/register", methods=["POST"])
def api_register():
    data = request.get_json(silent=True) or {}
    nombre   = data.get("nombre", "").strip()
    email    = data.get("email", "").strip()
    password = data.get("password", "")
    rol_id   = data.get("rol_id")

    if not nombre or not email or not password:
        return jsonify({"ok": False, "error": "nombre, email y password son obligatorios"}), 400

    cur = mysql.connection.cursor()
    cur.execute("SELECT id FROM usuarios WHERE email=%s", (email,))
    ya = cur.fetchone()
    if ya:
        cur.close()
        return jsonify({"ok": False, "error": "Email ya registrado"}), 400

    cur.execute(
        "INSERT INTO usuarios (nombre, email, password, rol_id) VALUES (%s, %s, %s, %s)",
        (nombre, email, generate_password_hash(password), rol_id)
    )
    mysql.connection.commit()
    cur.close()
    return jsonify({"ok": True, "message": "Usuario registrado"})

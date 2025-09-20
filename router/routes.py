from flask import Blueprint, render_template

roles_bp = Blueprint('roles', __name__, url_prefix='/roles')

@roles_bp.route('/')
def index():
    return render_template('roles/index.html')

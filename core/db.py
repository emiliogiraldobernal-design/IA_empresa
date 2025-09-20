from flask_mysqldb import MySQL

mysql = MySQL()

def init_db(app):
    """Inicializa MySQL usando config ya cargada en el app.config"""
    mysql.init_app(app)

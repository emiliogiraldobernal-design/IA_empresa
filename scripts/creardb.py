import os, MySQLdb
from dotenv import load_dotenv

load_dotenv()

CFG = {
    "host": os.getenv("MYSQL_HOST", "127.0.0.1"),
    "user": os.getenv("MYSQL_USER", "root"),
    "passwd": os.getenv("MYSQL_PASSWORD", ""),
    "db": os.getenv("MYSQL_DB", "erp_local"),
    "port": int(os.getenv("MYSQL_PORT", 3306)),
}

def crear_base(nombre):
    con = MySQLdb.connect(host=CFG["host"], user=CFG["user"], passwd=CFG["passwd"], port=CFG["port"])
    cur = con.cursor()
    cur.execute(f"CREATE DATABASE IF NOT EXISTS `{nombre}`;")
    con.commit()
    cur.close(); con.close()
    print(f"✅ DB `{nombre}` lista")

def _exec(sql):
    con = MySQLdb.connect(host=CFG["host"], user=CFG["user"], passwd=CFG["passwd"], db=CFG["db"], port=CFG["port"])
    cur = con.cursor()
    cur.execute(sql)
    con.commit()
    cur.close(); con.close()

def crear_tablas():
    _exec("""
    CREATE TABLE IF NOT EXISTS roles (
        id INT AUTO_INCREMENT PRIMARY KEY,
        nombre VARCHAR(50) NOT NULL UNIQUE
    ) ENGINE=InnoDB;""")

    _exec("""
    CREATE TABLE IF NOT EXISTS usuarios (
        id INT AUTO_INCREMENT PRIMARY KEY,
        nombre VARCHAR(100) NOT NULL,
        email VARCHAR(100) UNIQUE NOT NULL,
        password VARCHAR(255) NOT NULL,
        rol_id INT,
        FOREIGN KEY (rol_id) REFERENCES roles(id) ON DELETE SET NULL
    ) ENGINE=InnoDB;""")

    _exec("""
    CREATE TABLE IF NOT EXISTS permisos (
        id INT AUTO_INCREMENT PRIMARY KEY,
        nombre VARCHAR(100) NOT NULL UNIQUE
    ) ENGINE=InnoDB;""")

    _exec("""
    CREATE TABLE IF NOT EXISTS roles_permisos (
        rol_id INT,
        permiso_id INT,
        PRIMARY KEY (rol_id, permiso_id),
        FOREIGN KEY (rol_id) REFERENCES roles(id) ON DELETE CASCADE,
        FOREIGN KEY (permiso_id) REFERENCES permisos(id) ON DELETE CASCADE
    ) ENGINE=InnoDB;""")

    _exec("""
    CREATE TABLE IF NOT EXISTS inventarios (
        id INT AUTO_INCREMENT PRIMARY KEY,
        nombre_producto VARCHAR(100) NOT NULL,
        cantidad INT NOT NULL,
        precio DECIMAL(10,2) NOT NULL
    ) ENGINE=InnoDB;""")

    _exec("""
    CREATE TABLE IF NOT EXISTS facturas (
        id INT AUTO_INCREMENT PRIMARY KEY,
        usuario_id INT,
        fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        total DECIMAL(10,2) NOT NULL,
        FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
    ) ENGINE=InnoDB;""")

    print("✅ Tablas listas")

if __name__ == "__main__":
    crear_base(CFG["db"])
    crear_tablas()

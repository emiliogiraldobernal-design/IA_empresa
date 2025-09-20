# 🚀 ERP Conversacional con Flask

Este es un proyecto **ERP modular en Flask**, diseñado para manejar usuarios, roles, inventarios, facturación y ajustes administrativos.  
Se encuentra en desarrollo con arquitectura limpia y modular.

---

## 📌 Estructura del proyecto

Proyecto_ERP_IA/
├── app.py # Punto de entrada principal
├── ajustes/ # Módulo de ajustes
├── auth/ # Autenticación y login
├── core/ # Configuración y conexión DB
├── facturacion/ # Facturación
├── inventarios/ # Inventarios con submódulos
│ ├── productos/ # Gestión de productos
│ ├── categorias/ # Categorías de productos
│ ├── movimientos/ # Entradas/Salidas de inventario
│ ├── bodegas/ # Control de bodegas
│ └── proveedores/ # Gestión de proveedores
├── roles/ # Módulo de roles
├── usuarios/ # Módulo de usuarios
├── templates/ # Templates Jinja2
├── static/ # Archivos estáticos (CSS, JS)
└── scripts/ # Scripts de inicialización DB


---

## ⚙️ Instalación

1. Clonar el repositorio:
   ```bash
   git clone https://github.com/tuusuario/erp-flask.git
   cd erp-flask
Crear y activar entorno virtual:

bash
Copiar código
python -m venv .venv
# En Linux/Mac
source .venv/bin/activate
# En Windows PowerShell
.venv\Scripts\activate
Instalar dependencias:

bash
Copiar código
pip install -r requirements.txt
Crear la base de datos:

bash
Copiar código
python scripts/creardb.py
Ejecutar el servidor:

bash
Copiar código
flask run --debug
📂 Módulos principales
Usuarios → gestión de usuarios del sistema

Roles → asignación de permisos

Inventarios → productos, categorías, movimientos, bodegas, proveedores

Facturación → manejo de facturas

Ajustes → configuración del sistema

Auth → login/logout

🛠️ Tecnologías
Flask (backend web)

Flask-SQLAlchemy (ORM)

Bootstrap 5 (frontend básico)

Jinja2 (templates)

✅ Estado
En desarrollo activo. Próximos pasos:

Pulir navegación en templates

Integrar estilos CSS propios

Añadir reportes dinámicos

Conversacional AI hook

📄 Licencia
Proyecto privado — uso interno de iAnalitic.


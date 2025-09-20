import os
from dotenv import load_dotenv

def init_config(app):
    load_dotenv()

    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev_secret_key")

    # MySQL (usado por core/db.py)
    app.config["MYSQL_HOST"] = os.getenv("MYSQL_HOST", "127.0.0.1")
    app.config["MYSQL_USER"] = os.getenv("MYSQL_USER", "root")
    app.config["MYSQL_PASSWORD"] = os.getenv("MYSQL_PASSWORD", "")
    app.config["MYSQL_DB"] = os.getenv("MYSQL_DB", "erp_local")
    app.config["MYSQL_PORT"] = int(os.getenv("MYSQL_PORT", 3306))
    app.config["MYSQL_CURSORCLASS"] = "DictCursor"

    # Branding (para templates)
    app.config["BRAND_NAME"]  = os.getenv("BRAND_NAME", "IA Analytics")
    app.config["BRAND_LOGO"]  = os.getenv("BRAND_LOGO", "img/logo.svg")
    app.config["FAVICON"]     = os.getenv("FAVICON", "img/favicon.ico")

    @app.context_processor
    def inject_branding():
        return dict(
            BRAND_NAME=app.config["BRAND_NAME"],
            BRAND_LOGO=app.config["BRAND_LOGO"],
            FAVICON=app.config["FAVICON"]
        )

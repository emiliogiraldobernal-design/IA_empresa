from core.db import db

class Bodega(db.Model):
    __tablename__ = "bodegas"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), nullable=False, unique=True)
    ubicacion = db.Column(db.String(200), nullable=True)

    # Relación con productos
    productos = db.relationship("Producto", back_populates="bodega", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Bodega {self.nombre}>"

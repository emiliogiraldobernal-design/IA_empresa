from core.db import db

class Producto(db.Model):
    __tablename__ = "productos"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), nullable=False, unique=True)
    precio = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, nullable=False, default=0)

    # Relaciones
    categoria_id = db.Column(db.Integer, db.ForeignKey("categorias.id"), nullable=True)
    bodega_id = db.Column(db.Integer, db.ForeignKey("bodegas.id"), nullable=True)

    categoria = db.relationship("Categoria", back_populates="productos")
    bodega = db.relationship("Bodega", back_populates="productos")

    def __repr__(self):
        return f"<Producto {self.nombre}>"

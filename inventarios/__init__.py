# inventarios/__init__.py
"""
Paquete inventarios.

Exporta inventarios_bp para que app.py lo registre.
"""
from .router import inventarios_bp

__all__ = ["inventarios_bp"]

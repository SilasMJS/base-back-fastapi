"""Reúne a Base e todos os modelos, para o Alembic e o create_all enxergarem as tabelas.

Ao criar um modelo novo, importe-o aqui (exemplo: from app.models.usuario import Usuario).
"""

from app.db.base_class import Base

__all__ = ["Base"]

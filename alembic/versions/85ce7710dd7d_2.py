"""2

Revision ID: 85ce7710dd7d
Revises: ecb052566e57
Create Date: 2025-11-12 22:34:29.027117

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '85ce7710dd7d'
down_revision: Union[str, Sequence[str], None] = 'ecb052566e57'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass

"""Add

Revision ID: e536c5eba9af
Revises: 85ce7710dd7d
Create Date: 2025-11-13 15:01:51.060474

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e536c5eba9af'
down_revision: Union[str, Sequence[str], None] = '85ce7710dd7d'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass

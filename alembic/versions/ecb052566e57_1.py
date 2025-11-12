"""1

Revision ID: ecb052566e57
Revises: d4c5605ee1b2
Create Date: 2025-11-12 22:06:14.421083

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ecb052566e57'
down_revision: Union[str, Sequence[str], None] = 'd4c5605ee1b2'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass

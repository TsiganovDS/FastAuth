"""Add patronymic to users

Revision ID: d4c5605ee1b2
Revises: e2e32117efbf
Create Date: 2025-11-12 21:55:53.822043

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'd4c5605ee1b2'
down_revision: Union[str, Sequence[str], None] = 'e2e32117efbf'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass

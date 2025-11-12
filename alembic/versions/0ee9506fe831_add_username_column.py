"""add username column

Revision ID: 0ee9506fe831
Revises: ef95d70b5305
Create Date: 2025-11-11 21:02:40.722479

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0ee9506fe831'
down_revision: Union[str, Sequence[str], None] = 'ef95d70b5305'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.add_column('users', sa.Column('patronymic', sa.String(), nullable=True))

def downgrade():
    op.drop_column('users', 'patronymic')

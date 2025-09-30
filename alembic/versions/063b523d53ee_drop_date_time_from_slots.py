"""drop date_time from slots

Revision ID: 063b523d53ee
Revises: 0a7ec010565c
Create Date: 2025-09-30 05:13:27.310267

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = '063b523d53ee'
down_revision: Union[str, None] = '0a7ec010565c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.drop_column('slots', 'date_time')


def downgrade():
    op.add_column('slots', sa.Column('date_time', sa.TIMESTAMP(), nullable=False))


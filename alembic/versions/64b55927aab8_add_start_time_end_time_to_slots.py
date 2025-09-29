"""add start_time_end_time_to_slots

Revision ID: 64b55927aab8
Revises: 0b091d1415ac
Create Date: 2025-09-29 11:41:53.710042

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '64b55927aab8'
down_revision: Union[str, None] = '0b091d1415ac'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    # Add start_time and end_time columns
    op.add_column('slots', sa.Column('start_time', sa.DateTime(), nullable=True))
    op.add_column('slots', sa.Column('end_time', sa.DateTime(), nullable=True))

def downgrade():
    # Remove the columns if you rollback
    op.drop_column('slots', 'start_time')
    op.drop_column('slots', 'end_time')

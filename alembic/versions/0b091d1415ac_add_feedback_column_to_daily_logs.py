"""add feedback column to daily_logs

Revision ID: 0b091d1415ac
Revises: 44d55db87e79
Create Date: 2025-09-22 13:32:58.850598

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0b091d1415ac'
down_revision: Union[str, None] = '44d55db87e79'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('daily_logs', sa.Column('feedback', sa.Text(), nullable=True))

def downgrade() -> None:
    op.drop_column('daily_logs', 'feedback')


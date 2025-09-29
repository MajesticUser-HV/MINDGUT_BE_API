"""fill_missing_start_end_times

Revision ID: 64b962907b7f
Revises: 64b55927aab8
Create Date: 2025-09-29 11:54:03.317877

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '64b962907b7f'
down_revision: Union[str, None] = '64b55927aab8'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    # Fill NULL start_time and end_time with default values
    # Here we just set start_time = date_time, end_time = date_time + 1 hour
    op.execute("""
        UPDATE slots
        SET start_time = date_time,
            end_time = date_time + interval '1 hour'
        WHERE start_time IS NULL OR end_time IS NULL;
    """)

def downgrade():
    # Optional: revert changes to NULL
    op.execute("""
        UPDATE slots
        SET start_time = NULL,
            end_time = NULL
        WHERE start_time = date_time AND end_time = date_time + interval '1 hour';
    """)

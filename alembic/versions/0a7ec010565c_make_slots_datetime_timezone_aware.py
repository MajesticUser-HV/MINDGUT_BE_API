"""Make slots datetime timezone aware

Revision ID: 0a7ec010565c
Revises: e09ba42e6f87
Create Date: 2025-09-30 05:06:18.691621

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0a7ec010565c'
down_revision: Union[str, None] = 'e09ba42e6f87'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    # Change slot_date, slot_start_date, slot_end_date to timestamptz
    op.alter_column("slots", "slot_date",
        type_=sa.DateTime(timezone=True),
        existing_type=sa.DateTime(timezone=False),
        existing_nullable=False
    )
    op.alter_column("slots", "slot_start_date",
        type_=sa.DateTime(timezone=True),
        existing_type=sa.DateTime(timezone=False),
        existing_nullable=False
    )
    op.alter_column("slots", "slot_end_date",
        type_=sa.DateTime(timezone=True),
        existing_type=sa.DateTime(timezone=False),
        existing_nullable=False
    )


def downgrade():
    # Rollback to naive timestamps if needed
    op.alter_column("slots", "slot_date",
        type_=sa.DateTime(timezone=False),
        existing_type=sa.DateTime(timezone=True),
        existing_nullable=False
    )
    op.alter_column("slots", "slot_start_date",
        type_=sa.DateTime(timezone=False),
        existing_type=sa.DateTime(timezone=True),
        existing_nullable=False
    )
    op.alter_column("slots", "slot_end_date",
        type_=sa.DateTime(timezone=False),
        existing_type=sa.DateTime(timezone=True),
        existing_nullable=False
    )
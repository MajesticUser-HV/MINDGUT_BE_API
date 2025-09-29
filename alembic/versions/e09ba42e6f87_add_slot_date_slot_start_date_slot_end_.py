"""Add slot_date, slot_start_date, slot_end_date to slots

Revision ID: e09ba42e6f87
Revises: 64b962907b7f
Create Date: 2025-09-29 12:48:40.681648
"""

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision = 'e09ba42e6f87'
down_revision = '64b962907b7f'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        'slots',
        sa.Column('slot_date', sa.DateTime(timezone=True), nullable=False, server_default=sa.text('now()'))
    )
    op.add_column(
        'slots',
        sa.Column('slot_start_date', sa.DateTime(timezone=True), nullable=False, server_default=sa.text('now()'))
    )
    op.add_column(
        'slots',
        sa.Column('slot_end_date', sa.DateTime(timezone=True), nullable=False, server_default=sa.text('now()'))
    )


def downgrade():
    # Optional: add back the old column if you dropped it
    # op.add_column('slots', sa.Column('date_time', sa.DateTime(timezone=True), nullable=False))

    op.drop_column('slots', 'slot_end_date')
    op.drop_column('slots', 'slot_start_date')
    op.drop_column('slots', 'slot_date')

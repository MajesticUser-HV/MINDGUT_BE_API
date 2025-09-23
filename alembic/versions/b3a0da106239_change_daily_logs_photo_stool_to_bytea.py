"""Change daily_logs photo/stool to BYTEA

Revision ID: b3a0da106239
Revises: 141dd318b54d
Create Date: 2025-09-19 07:47:20.313386

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b3a0da106239'
down_revision: Union[str, None] = '141dd318b54d'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema: change photo_meal and stool_pic to BYTEA."""
    op.alter_column(
        'daily_logs',
        'photo_meal',
        existing_type=sa.VARCHAR(),
        type_=sa.LargeBinary(),
        existing_nullable=True
    )
    op.alter_column(
        'daily_logs',
        'stool_pic',
        existing_type=sa.VARCHAR(),
        type_=sa.LargeBinary(),
        existing_nullable=True
    )


def downgrade() -> None:
    """Downgrade schema: revert photo_meal and stool_pic to VARCHAR."""
    op.alter_column(
        'daily_logs',
        'photo_meal',
        existing_type=sa.LargeBinary(),
        type_=sa.VARCHAR(),
        existing_nullable=True
    )
    op.alter_column(
        'daily_logs',
        'stool_pic',
        existing_type=sa.LargeBinary(),
        type_=sa.VARCHAR(),
        existing_nullable=True
    )

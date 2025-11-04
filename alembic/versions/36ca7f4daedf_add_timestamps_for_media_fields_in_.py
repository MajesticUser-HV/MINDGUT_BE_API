"""add timestamps and new fields to daily_logs"""

from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

revision: str = '36ca7f4daedf'   
down_revision: Union[str, None] = '063b523d53ee'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Add new fields to daily_logs table."""
    op.add_column('daily_logs', sa.Column('snacks', sa.String(), nullable=True))
    op.add_column('daily_logs', sa.Column('water_intake', sa.String(), nullable=True))
    op.add_column('daily_logs', sa.Column('photo_meal_timestamp', sa.DateTime(), nullable=True))
    op.add_column('daily_logs', sa.Column('stool_pic_timestamp', sa.DateTime(), nullable=True))
    op.add_column('daily_logs', sa.Column('pdf_report', sa.LargeBinary(), nullable=True))
    op.add_column('daily_logs', sa.Column('pdf_report_timestamp', sa.DateTime(), nullable=True))


def downgrade() -> None:
    """Remove new fields from daily_logs table."""
    op.drop_column('daily_logs', 'pdf_report_timestamp')
    op.drop_column('daily_logs', 'pdf_report')
    op.drop_column('daily_logs', 'stool_pic_timestamp')
    op.drop_column('daily_logs', 'photo_meal_timestamp')
    op.drop_column('daily_logs', 'water_intake')
    op.drop_column('daily_logs', 'snacks')

"""Add missing daily_logs columns

Revision ID: 141dd318b54d
Revises: 0eb81e3e80a4
Create Date: 2025-09-19 06:38:10.699368
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = '141dd318b54d'
down_revision: Union[str, None] = '0eb81e3e80a4'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # --- daily_logs changes ---
    op.add_column('daily_logs', sa.Column('symptoms', sa.String(), nullable=True))

    op.alter_column('daily_logs', 'patient_id',
                    existing_type=sa.VARCHAR(),
                    nullable=True)

    op.alter_column('daily_logs', 'entered_date',
                    existing_type=sa.DATE(),
                    nullable=False)

    # If you want to store images as bytea
    op.alter_column('daily_logs', 'photo_meal',
                    existing_type=sa.VARCHAR(),
                    type_=sa.LargeBinary(),
                    postgresql_using='photo_meal::bytea')

    op.alter_column('daily_logs', 'stool_pic',
                    existing_type=sa.VARCHAR(),
                    type_=sa.LargeBinary(),
                    postgresql_using='stool_pic::bytea')

    # --- patients table changes ---
    # 1. create sequence for new id
    op.execute("CREATE SEQUENCE IF NOT EXISTS patients_id_seq")

    # 2. add id column as nullable first
    op.add_column('patients', sa.Column('id', sa.Integer(), nullable=True))

    # 3. populate existing rows
    op.execute("UPDATE patients SET id = nextval('patients_id_seq')")

    # 4. alter column to not null and set default
    op.alter_column('patients', 'id',
                    nullable=False,
                    server_default=sa.text("nextval('patients_id_seq')"))

    # 5. create index if needed
    op.create_index(op.f('ix_patients_id'), 'patients', ['id'], unique=False)


def downgrade() -> None:
    """Downgrade schema."""
    # --- patients table downgrade ---
    op.drop_index(op.f('ix_patients_id'), table_name='patients')
    op.drop_column('patients', 'id')
    op.execute("DROP SEQUENCE IF EXISTS patients_id_seq")

    # --- daily_logs downgrade ---
    op.alter_column('daily_logs', 'stool_pic',
                    existing_type=sa.LargeBinary(),
                    type_=sa.VARCHAR())

    op.alter_column('daily_logs', 'photo_meal',
                    existing_type=sa.LargeBinary(),
                    type_=sa.VARCHAR())

    op.alter_column('daily_logs', 'entered_date',
                    existing_type=sa.DATE(),
                    nullable=True)

    op.alter_column('daily_logs', 'patient_id',
                    existing_type=sa.VARCHAR(),
                    nullable=False)

    op.drop_column('daily_logs', 'symptoms')

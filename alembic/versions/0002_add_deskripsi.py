"""add deskripsi column to matkul

Revision ID: 0002_add_deskripsi
Revises: 0001_initial_matkul
Create Date: 2026-12-07 00:00:00.000000
"""
from alembic import op
import sqlalchemy as sa

revision = '0002_add_deskripsi'
down_revision = '0001_initial_matkul'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column('matkul', sa.Column('deskripsi', sa.String(), nullable=True))


def downgrade():
    op.drop_column('matkul', 'deskripsi')

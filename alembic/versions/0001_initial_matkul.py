"""initial matkul table

Revision ID: 0001_initial_matkul
Revises:
Create Date: 2026-12-07 00:00:00.000000
"""
from alembic import op
import sqlalchemy as sa

revision = '0001_initial_matkul'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        'matkul',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('kode', sa.String(length=12), nullable=False),
        sa.Column('nama', sa.String(), nullable=False),
        sa.Column('sks', sa.Integer(), nullable=False),
        sa.CheckConstraint('sks BETWEEN 1 AND 6', name='chk_matkul_sks'),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('kode', name='uq_matkul_kode')
    )
    op.create_index(op.f('ix_matkul_kode'), 'matkul', ['kode'], unique=False)
    op.create_index(op.f('ix_matkul_id'), 'matkul', ['id'], unique=False)


def downgrade():
    op.drop_index(op.f('ix_matkul_id'), table_name='matkul')
    op.drop_index(op.f('ix_matkul_kode'), table_name='matkul')
    op.drop_table('matkul')

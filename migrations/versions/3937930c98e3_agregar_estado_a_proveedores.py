"""Agregar estado a proveedores

Revision ID: 3937930c98e3
Revises: b4e1d872eb8f
Create Date: 2026-11-22 16:51:50.649345
"""

from alembic import op
import sqlalchemy as sa

revision = '3937930c98e3'
down_revision = 'b4e1d872eb8f'
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table('proveedores', schema=None) as batch_op:
        batch_op.add_column(
            sa.Column(
                'estado',
                sa.Boolean(),
                nullable=False,
                server_default=sa.true()
            )
        )


def downgrade():
    with op.batch_alter_table('proveedores', schema=None) as batch_op:
        batch_op.drop_column('estado')

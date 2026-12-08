"""add content column on posts table

Revision ID: f22a4adfe35c
Revises: ecb8bdb7ea4e
Create Date: 2026-12-07 22:21:42.160652

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f22a4adfe35c'
down_revision: Union[str, Sequence[str], None] = 'ecb8bdb7ea4e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("posts",sa.Column("content",sa.String,nullable=False,))
    pass


def downgrade() -> None:
    op.drop_column("posts","content")
    pass

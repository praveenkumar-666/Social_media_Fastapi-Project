"""create posts table

Revision ID: ecb8bdb7ea4e
Revises: 
Create Date: 2026-12-07 16:38:27.903737

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ecb8bdb7ea4e'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table("posts",sa.Column("id",sa.Integer,primary_key=True,nullable=False),sa.Column("title",sa.String,nullable=False))
    pass


def downgrade() -> None:
    op.drop_table()
    pass

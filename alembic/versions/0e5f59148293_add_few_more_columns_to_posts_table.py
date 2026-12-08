"""add few more columns to posts table

Revision ID: 0e5f59148293
Revises: 3160323cdbbc
Create Date: 2026-12-07 22:47:46.879085

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0e5f59148293'
down_revision: Union[str, Sequence[str], None] = '3160323cdbbc'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
     op.add_column('posts', sa.Column(
    'published', sa.Boolean(), nullable=False, server_default='TRUE'),)
     op.add_column('posts', sa.Column(
    'created_at', sa.TIMESTAMP(timezone=True), nullable=False, server_default=sa.text(
        'NOW()')),)
     pass
 

def downgrade() -> None:
    op.drop_column('posts','published')
    op.drop_column('posts',"created_at")
    pass

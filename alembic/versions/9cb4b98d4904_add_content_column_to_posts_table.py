"""add content column to posts table

Revision ID: 9cb4b98d4904
Revises: cfd0a83c6728
Create Date: 2025-12-03 16:10:48.757641

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '9cb4b98d4904'
down_revision: Union[str, Sequence[str], None] = 'cfd0a83c6728'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table('posts',sa.Column('id',sa.Integer(),nullable= False,primary_key = True),
                    sa.Column('title',sa.String(),nullable = False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table('posts')
    pass

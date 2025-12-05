"""add content to posts

Revision ID: 80fcbf026d3a
Revises: 1d04307eef15
Create Date: 2025-12-04 15:48:54.908188

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '80fcbf026d3a'
down_revision: Union[str, Sequence[str], None] = '1d04307eef15'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.add_column('posts',sa.Column('content',sa.String(),nullable = False))
    pass


def downgrade():
    op.drop_column('posts','content')
    pass

"""add few columns to posts

Revision ID: ff53b9f366ed
Revises: 80fcbf026d3a
Create Date: 2025-12-04 15:53:00.761262

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ff53b9f366ed'
down_revision: Union[str, Sequence[str], None] = '80fcbf026d3a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('posts',sa.Column(
        'published',sa.Boolean(),nullable = False, server_default = 'TRUE')),
    op.add_column('posts',sa.Column(
        'created_at',sa.TIMESTAMP(timezone=True),nullable = False, server_default= sa.text('NOW()')))
    
    pass


def downgrade():
     op.drop_column('posts','published')
     op.drop_column('posts','created_at')
  
     pass

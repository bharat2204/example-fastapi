"""add content column to post table

Revision ID: cfd0a83c6728
Revises: b3410a98edfe
Create Date: 2025-12-03 16:01:03.644724

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'cfd0a83c6728'
down_revision: Union[str, Sequence[str], None] = 'b3410a98edfe'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.add_column('posts',sa.Column('content',sa.String(),nullable = False))
    
    pass

def downgrade():
    op.drop_column('posts','content')
    pass
    

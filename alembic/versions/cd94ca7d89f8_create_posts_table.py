"""create posts table

Revision ID: cd94ca7d89f8
Revises: 28e6d8bdf9e1
Create Date: 2025-12-04 15:32:53.250832

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'cd94ca7d89f8'
down_revision: Union[str, Sequence[str], None] = '28e6d8bdf9e1'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
     op.create_table('posts',sa.Column('id',sa.Integer(),nullable= False,primary_key = True),
                    sa.Column('title',sa.String(),nullable = False))
    
   
     pass


def downgrade():
    op.drop_table('posts')
    
    pass

"""create table

Revision ID: b3410a98edfe
Revises: 
Create Date: 2025-12-03 15:28:03.560349

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b3410a98edfe'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.create_table('posts',sa.Column('id',sa.Integer(),nullable= False,primary_key = True),
                    sa.Column('title',sa.String(),nullable = False))
    
   
    pass


def downgrade() -> None:
   op.drop_table("posts")
   pass

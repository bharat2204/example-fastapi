"""add users table

Revision ID: ef83ed17b172
Revises: ff6de4d97ae1
Create Date: 2025-12-04 12:13:32.548800

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ef83ed17b172'
down_revision: Union[str, Sequence[str], None] = 'ff6de4d97ae1'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
  
        op.create_table('users',
                    sa.Column('id', sa.Integer(),nullable = False),
                    sa.Column('email',sa.String(),nullable = False),
                    sa.Column('password',sa.String(),nullable = False),
                    sa.Column('created_at',sa.TIMESTAMP(timezone = True),
                              server_default = sa.text('now()'),nullable = False),
                    sa.PrimaryKeyConstraint('id'),
                    sa.UniqueConstraint('email')
    )
    
        pass


def downgrade():
    op.drop_table('users')
   
    pass

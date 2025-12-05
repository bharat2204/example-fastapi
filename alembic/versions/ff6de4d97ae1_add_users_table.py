"""add users table

Revision ID: ff6de4d97ae1
Revises: aab953b1f491
Create Date: 2025-12-04 12:03:49.363486

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ff6de4d97ae1'
down_revision: Union[str, Sequence[str], None] = 'aab953b1f491'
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

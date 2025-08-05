"""Create phone number from user column

Revision ID: 6d89f158817a
Revises: 
Create Date: 2025-08-01 09:35:12.624887

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '6d89f158817a'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('users',sa.Column('phone_number',sa.String(),nullable=True))



def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('users','phone_number')

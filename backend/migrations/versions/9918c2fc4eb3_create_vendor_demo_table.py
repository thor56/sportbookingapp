"""create vendor demo table

Revision ID: 9918c2fc4eb3
Revises: 
Create Date: 2025-11-22 21:22:24.435412
"""

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision = '9918c2fc4eb3'
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table(
        'vendor_demo',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('slug', sa.String(150), unique=True, nullable=False),
        sa.Column('name', sa.String(200), nullable=False),
        sa.Column('logo_url', sa.Text(), nullable=True),
        sa.Column('primary_color', sa.String(20), nullable=True),
        sa.Column('secondary_color', sa.String(20), nullable=True),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.func.now()),
    )

def downgrade():
    op.drop_table('vendor_demo')

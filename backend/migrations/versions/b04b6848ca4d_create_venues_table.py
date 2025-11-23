"""create venues table

Revision ID: b04b6848ca4d
Revises: 9918c2fc4eb3
Create Date: 2025-11-23 17:02:08.024032
"""

from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision = 'b04b6848ca4d'
down_revision = '9918c2fc4eb3'
branch_labels = None
depends_on = None

def upgrade():
    op.create_table(
        'venues',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('vendor_id', postgresql.UUID(as_uuid=True), sa.ForeignKey('vendor_demo.id')),
        sa.Column('name', sa.String(200), nullable=False),
        sa.Column('address', sa.Text(), nullable=True),
        sa.Column('city', sa.String(100), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('images', postgresql.JSONB, nullable=True),
        sa.Column('primary_sport', sa.String(50), nullable=False),
        sa.Column('amenities', postgresql.JSONB, nullable=True),
        sa.Column('price_per_hour', sa.Integer, nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.func.now()),
    )

def downgrade():
    op.drop_table('venues')

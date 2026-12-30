"""create homes table

Revision ID: fd935c5f6d9e
Revises: 33c149b3acde
Create Date: 2026-12-28 23:08:56.884658

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'fd935c5f6d9e'
down_revision: Union[str, Sequence[str], None] = '33c149b3acde'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Create homes table
    op.create_table(
        "homes",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", sa.String(100), nullable=False),
        sa.Column("address", sa.String(255), nullable=True),
        sa.Column("owner_id", sa.Integer(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now()
        ),
        sa.ForeignKeyConstraint(["owner_id"], ["users.id"])
    )

    op.create_index("ix_homes_id", "homes", ["id"])


def downgrade() -> None:
    op.drop_table("homes")



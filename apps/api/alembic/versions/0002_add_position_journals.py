from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op


revision: str = "0002_add_position_journals"
down_revision: str | None = "0001_initial_schema"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "position_journals",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("position_id", sa.Integer(), sa.ForeignKey("positions.id"), nullable=False),
        sa.Column("thesis", sa.Text(), nullable=True),
        sa.Column("invalidation_price", sa.Float(), nullable=True),
        sa.Column("review_trigger", sa.String(length=256), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.Column("updated_at", sa.DateTime(), nullable=False),
        sa.UniqueConstraint("position_id", name="uq_position_journal_position"),
    )
    op.create_index("ix_position_journals_position_id", "position_journals", ["position_id"])


def downgrade() -> None:
    op.drop_index("ix_position_journals_position_id", table_name="position_journals")
    op.drop_table("position_journals")

"""Join the fork's previous merge head to the latest upstream migration head.

Revision ID: 0068_merge_fork_upstream_heads
Revises: 0067_remove_think_runner_only, 0057_merge_fork_upstream_heads
"""

revision = '0068_merge_fork_upstream_heads'
down_revision = ('0067_remove_think_runner_only', '0057_merge_fork_upstream_heads')
branch_labels = None
depends_on = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass

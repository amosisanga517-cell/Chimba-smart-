"""Persist scientific job execution attempt, worker identity and lease metadata."""
from alembic import op
import sqlalchemy as sa

revision = '0017_job_execution_lease'
down_revision = '0016_tenant_record_corrections'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column('jobs', sa.Column('execution_attempt', sa.Integer(), nullable=False, server_default='0'))
    op.add_column('jobs', sa.Column('worker_id', sa.String(length=160), nullable=True))
    op.add_column('jobs', sa.Column('lease_expires_at', sa.DateTime(timezone=True), nullable=True))


def downgrade():
    op.drop_column('jobs', 'lease_expires_at')
    op.drop_column('jobs', 'worker_id')
    op.drop_column('jobs', 'execution_attempt')

"""Add immutable import manifests and append-only sample custody history."""
from alembic import op
import sqlalchemy as sa

revision = '0018_import_custody'
down_revision = '0017_job_execution_lease'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        'import_manifests',
        sa.Column('id', sa.String(length=36), nullable=False),
        sa.Column('project_id', sa.String(length=36), nullable=False),
        sa.Column('record_type', sa.String(length=80), nullable=False),
        sa.Column('filename', sa.String(length=255), nullable=False),
        sa.Column('file_sha256', sa.String(length=64), nullable=False),
        sa.Column('format', sa.String(length=20), nullable=False),
        sa.Column('mapping_json', sa.Text(), nullable=False),
        sa.Column('software_version', sa.String(length=40), nullable=False),
        sa.Column('importing_user_id', sa.String(length=36), nullable=False),
        sa.Column('importing_username', sa.String(length=100), nullable=False),
        sa.Column('total_rows', sa.Integer(), nullable=False, server_default='0'),
        sa.Column('accepted_rows', sa.Integer(), nullable=False, server_default='0'),
        sa.Column('rejected_rows', sa.Integer(), nullable=False, server_default='0'),
        sa.Column('duplicate_rows', sa.Integer(), nullable=False, server_default='0'),
        sa.Column('warning_count', sa.Integer(), nullable=False, server_default='0'),
        sa.Column('status', sa.String(length=20), nullable=False, server_default='validated'),
        sa.Column('rejected_json', sa.Text(), nullable=True),
        sa.Column('created_at_utc', sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('project_id','file_sha256','record_type',name='uq_project_import_file'),
    )
    op.create_index('ix_import_manifests_project_id', 'import_manifests', ['project_id'], unique=False)
    op.create_index('ix_import_manifests_file_sha256', 'import_manifests', ['file_sha256'], unique=False)
    op.create_index('ix_import_project_created', 'import_manifests', ['project_id','created_at_utc'], unique=False)

    op.create_table(
        'sample_custody_events',
        sa.Column('id', sa.String(length=36), nullable=False),
        sa.Column('project_id', sa.String(length=36), nullable=False),
        sa.Column('sample_id', sa.String(length=80), nullable=False),
        sa.Column('batch_id', sa.String(length=100), nullable=True),
        sa.Column('event_type', sa.String(length=40), nullable=False),
        sa.Column('from_party', sa.String(length=160), nullable=True),
        sa.Column('to_party', sa.String(length=160), nullable=True),
        sa.Column('transfer_method', sa.String(length=80), nullable=True),
        sa.Column('seal_number', sa.String(length=100), nullable=True),
        sa.Column('condition', sa.String(length=40), nullable=False, server_default='unknown'),
        sa.Column('location', sa.String(length=200), nullable=True),
        sa.Column('occurred_at_utc', sa.DateTime(timezone=True), nullable=False),
        sa.Column('signature_evidence', sa.String(length=500), nullable=True),
        sa.Column('discrepancy_notes', sa.Text(), nullable=True),
        sa.Column('actor_id', sa.String(length=36), nullable=False),
        sa.Column('actor_username', sa.String(length=100), nullable=False),
        sa.Column('created_at_utc', sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint('id'),
    )
    op.create_index('ix_sample_custody_events_project_id', 'sample_custody_events', ['project_id'], unique=False)
    op.create_index('ix_custody_project_sample', 'sample_custody_events', ['project_id','sample_id'], unique=False)
    op.create_index('ix_custody_project_batch', 'sample_custody_events', ['project_id','batch_id'], unique=False)


def downgrade():
    op.drop_index('ix_custody_project_batch', table_name='sample_custody_events')
    op.drop_index('ix_custody_project_sample', table_name='sample_custody_events')
    op.drop_index('ix_sample_custody_events_project_id', table_name='sample_custody_events')
    op.drop_table('sample_custody_events')
    op.drop_index('ix_import_project_created', table_name='import_manifests')
    op.drop_index('ix_import_manifests_file_sha256', table_name='import_manifests')
    op.drop_index('ix_import_manifests_project_id', table_name='import_manifests')
    op.drop_table('import_manifests')

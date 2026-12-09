"""Add organization tenant boundaries and controlled geological record corrections."""
from alembic import op
import sqlalchemy as sa

revision = '0016_tenant_record_corrections'
down_revision = '0015_job_execution_artifacts'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        'organizations',
        sa.Column('id', sa.String(length=36), nullable=False),
        sa.Column('name', sa.String(length=200), nullable=False),
        sa.Column('code', sa.String(length=100), nullable=False),
        sa.Column('active', sa.Boolean(), nullable=False, server_default=sa.text('true')),
        sa.Column('created_at', sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('code'),
    )
    op.create_index('ix_organizations_code', 'organizations', ['code'], unique=True)
    op.add_column('users', sa.Column('organization_id', sa.String(length=36), nullable=True))
    op.create_index('ix_users_organization_id', 'users', ['organization_id'], unique=False)
    op.add_column('projects', sa.Column('organization_id', sa.String(length=36), nullable=True))
    op.create_index('ix_projects_organization_id', 'projects', ['organization_id'], unique=False)
    op.create_table(
        'geological_record_corrections',
        sa.Column('id', sa.String(length=36), nullable=False),
        sa.Column('project_id', sa.String(length=36), nullable=False),
        sa.Column('record_uuid', sa.String(length=36), nullable=False),
        sa.Column('record_type', sa.String(length=80), nullable=False),
        sa.Column('original_payload_json', sa.Text(), nullable=False),
        sa.Column('corrected_payload_json', sa.Text(), nullable=False),
        sa.Column('reason', sa.Text(), nullable=False),
        sa.Column('status', sa.String(length=20), nullable=False, server_default='pending'),
        sa.Column('requested_by', sa.String(length=36), nullable=False),
        sa.Column('reviewed_by', sa.String(length=36), nullable=True),
        sa.Column('requested_at', sa.DateTime(timezone=True), nullable=False),
        sa.Column('reviewed_at', sa.DateTime(timezone=True), nullable=True),
        sa.PrimaryKeyConstraint('id'),
    )
    op.create_index(
        'ix_geological_corrections_project_record',
        'geological_record_corrections',
        ['project_id', 'record_uuid'],
        unique=False,
    )
    op.create_index(
        'ix_geological_record_corrections_project_id',
        'geological_record_corrections',
        ['project_id'],
        unique=False,
    )
    op.create_index(
        'ix_geological_record_corrections_record_uuid',
        'geological_record_corrections',
        ['record_uuid'],
        unique=False,
    )


def downgrade():
    op.drop_index('ix_geological_record_corrections_record_uuid', table_name='geological_record_corrections')
    op.drop_index('ix_geological_record_corrections_project_id', table_name='geological_record_corrections')
    op.drop_index('ix_geological_corrections_project_record', table_name='geological_record_corrections')
    op.drop_table('geological_record_corrections')
    op.drop_index('ix_projects_organization_id', table_name='projects')
    op.drop_column('projects', 'organization_id')
    op.drop_index('ix_users_organization_id', table_name='users')
    op.drop_column('users', 'organization_id')
    op.drop_index('ix_organizations_code', table_name='organizations')
    op.drop_table('organizations')

from alembic import op
import sqlalchemy as sa

revision = "001"
down_revision = None


def upgrade():
    """
    Создание таблицы people
    """
    op.create_table(
        "people",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("name", sa.String(255), nullable=False),
        sa.Column("birth_year", sa.String(32)),
        sa.Column("eye_color", sa.String(64)),
        sa.Column("gender", sa.String(32)),
        sa.Column("hair_color", sa.String(64)),
        sa.Column("homeworld", sa.String(255)),
        sa.Column("mass", sa.String(32)),
        sa.Column("skin_color", sa.String(64)),
    )


def downgrade():
    """
    Откат миграции
    """
    op.drop_table("people")
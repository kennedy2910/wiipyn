from app.core.database import Base
from app.core.config import settings
from sqlalchemy import engine_from_config, pool
from alembic import context
import app.modules.users.models  # importa as models
import app.modules.users.models
import app.modules.assessments.models
import app.modules.assessments.models_qi
import app.modules.assessments.models_vocational
import app.modules.results.models_qi
import app.modules.results.models_vocational
import app.modules.results.models_report

config = context.config
config.set_main_option("sqlalchemy.url", settings.DATABASE_URL)

target_metadata = Base.metadata

def run_migrations_offline():
    context.configure(
        url=settings.DATABASE_URL,
        target_metadata=target_metadata,
        literal_binds=True,
    )
    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online():
    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()

import os
import sys
from logging.config import fileConfig

from sqlalchemy import engine_from_config, pool
from alembic import context
from dotenv import load_dotenv

# -------------------------------
# ✅ 1. Add project root to path
# -------------------------------
BASE_DIR = os.path.dirname(os.path.dirname(__file__))  # one level up (task_project/)
if BASE_DIR not in sys.path:
    sys.path.append(BASE_DIR)

# -------------------------------
# ✅ 2. Load environment variables
# -------------------------------
load_dotenv(os.path.join(BASE_DIR, ".env"))

# -------------------------------
# ✅ 3. Alembic Config + DB URL
# -------------------------------
config = context.config
fileConfig(config.config_file_name)
db_url = os.getenv("DATABASE_URL")
if not db_url:
    raise ValueError("DATABASE_URL not found. Check your .env file.")
config.set_main_option("sqlalchemy.url", db_url)

# -------------------------------
# ✅ 4. Import Base & Models
# -------------------------------
from app.src.core.database import Base

# import ALL models here
import app.src.models  # runs __init__.py
import app.src.models.task_model  # explicit safety import

target_metadata = Base.metadata

# -------------------------------
# ✅ 5. Migration Functions
# -------------------------------
def run_migrations_offline():
    """Run migrations in 'offline' mode."""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        compare_type=True,
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    """Run migrations in 'online' mode."""
    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,  # detect type/length changes
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()

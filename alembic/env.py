import asyncio
from logging.config import fileConfig
from sqlalchemy import pool
from sqlalchemy.engine import Connection
from sqlalchemy.ext.asyncio import async_engine_from_config
from alembic import context
from alembic.autogenerate import rewriter
from alembic.operations import ops
from sqlmodel import SQLModel
# ── Imports des modèles
from models.book import Book # adapte selon les modèles du projet
# ── URL DB
from db.database import DATABASE_URL
# ── Alembic Config
config = context.config
config.set_main_option("sqlalchemy.url", DATABASE_URL)
# ── Logging
if config.config_file_name is not None:
 fileConfig(config.config_file_name)
# ── Metadata SQLModel
target_metadata = SQLModel.metadata
# ── Hook : injecte "import sqlmodel" automatiquement dans chaque migration
writer = rewriter.Rewriter()
@writer.rewrites(ops.MigrationScript)
def inject_sqlmodel_import(context, revision, op):
    op.imports.add("import sqlmodel")
    return op
# ── Mode Offline
def run_migrations_offline() -> None:
    context.configure(
    url=DATABASE_URL,
    target_metadata=target_metadata,
    literal_binds=True,
    compare_type=True,
    process_revision_directives=writer, # ← hook actif
    )
    with context.begin_transaction():
        context.run_migrations()
# ── Mode Online (async)
def do_run_migrations(connection: Connection) -> None:
    context.configure(
    connection=connection,
    target_metadata=target_metadata,
    compare_type=True,
    process_revision_directives=writer, # ← hook actif
    )
    with context.begin_transaction():
        context.run_migrations()
async def run_async_migrations() -> None:
    connectable = async_engine_from_config(
    config.get_section(config.config_ini_section, {}),
    prefix="sqlalchemy.",
    poolclass=pool.NullPool,
    )
    async with connectable.connect() as connection:
        await connection.run_sync(do_run_migrations)
    await connectable.dispose()
def run_migrations_online() -> None:
    asyncio.run(run_async_migrations())
# ── Point d'entrée
if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
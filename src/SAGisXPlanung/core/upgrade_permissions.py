"""Checks whether the connected database user may run the database upgrade.

The upgrade scripts alter, replace and drop existing objects (``ALTER TABLE``, ``ALTER TYPE``, ``DROP TYPE``,
``CREATE OR REPLACE FUNCTION``, ``DROP FUNCTION``, ``DROP OPERATOR``, ``CREATE INDEX`` and ``DROP TRIGGER`` on
existing tables, ...) and create new ones. PostgreSQL has no ALTER or DROP privilege: altering, replacing or dropping
an object is allowed to its owner (or a member of the owning role) only, creating objects requires the ``CREATE``
privilege on the schema. Superusers pass both checks.

Ownership is checked for tables, sequences, views, enumeration types, domains, functions and operators of the schema
holding ``alembic_version``. Indexes and triggers always belong to the owner of their table and need no check of
their own.
"""

import logging
from dataclasses import dataclass, field

from sqlalchemy import text
from sqlalchemy.engine import Engine

logger = logging.getLogger(__name__)

# Objects of extensions (e.g. PostGIS' spatial_ref_sys and its functions) are left out: the upgrade does not alter
# them, and they often belong to another role than the XPlan objects.
_PERMISSION_QUERY = text("""
WITH xplan_schema AS (
    SELECT relnamespace AS oid FROM pg_class WHERE oid = to_regclass('alembic_version')
), objects AS (
    SELECT 'pg_class'::regclass AS classid, c.oid, c.relowner AS owner
    FROM pg_class c JOIN xplan_schema s ON c.relnamespace = s.oid
    WHERE c.relkind IN ('r', 'p', 'S', 'v', 'm')
    UNION ALL
    SELECT 'pg_type'::regclass, t.oid, t.typowner
    FROM pg_type t JOIN xplan_schema s ON t.typnamespace = s.oid
    WHERE t.typtype IN ('e', 'd')
    UNION ALL
    SELECT 'pg_proc'::regclass, p.oid, p.proowner
    FROM pg_proc p JOIN xplan_schema s ON p.pronamespace = s.oid
    UNION ALL
    SELECT 'pg_operator'::regclass, o.oid, o.oprowner
    FROM pg_operator o JOIN xplan_schema s ON o.oprnamespace = s.oid
), owners AS (
    SELECT DISTINCT o.owner
    FROM objects o
    WHERE NOT EXISTS (SELECT 1 FROM pg_depend d
                      WHERE d.classid = o.classid AND d.objid = o.oid AND d.deptype = 'e')
)
SELECT
    current_user,
    (SELECT has_schema_privilege(current_user, s.oid, 'CREATE') FROM xplan_schema s),
    ARRAY(SELECT pg_get_userbyid(o.owner) FROM owners o
          WHERE NOT pg_has_role(current_user, o.owner, 'USAGE') ORDER BY 1)
""")


@dataclass
class UpgradePermissions:
    """Result of the permission check. ``checked`` is False if the check itself failed."""
    user_name: str = ''
    checked: bool = False
    can_create: bool = False
    missing_owners: list[str] = field(default_factory=list)

    @property
    def sufficient(self) -> bool:
        return self.checked and self.can_create and not self.missing_owners


def check_upgrade_permissions(engine: Engine) -> UpgradePermissions:
    """Checks the rights of the engine's database user for the upgrade. Never raises."""
    try:
        with engine.connect() as connection:
            user_name, can_create, missing_owners = connection.execute(_PERMISSION_QUERY).one()
    except Exception as e:
        logger.warning(f'Berechtigungen für das Datenbank-Upgrade konnten nicht geprüft werden: {e}')
        return UpgradePermissions()

    return UpgradePermissions(
        user_name=user_name,
        checked=True,
        can_create=bool(can_create),
        missing_owners=list(missing_owners or []),
    )

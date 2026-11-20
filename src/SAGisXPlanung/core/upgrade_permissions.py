"""Checks whether the connected database user may run the database upgrade.

The upgrade scripts mostly alter existing tables and enumeration types (``ALTER TABLE``, ``ALTER TYPE``) and create
new ones. PostgreSQL allows altering an object only to its owner (or a member of the owning role) and creating
objects only with the ``CREATE`` privilege on the schema. Superusers pass both checks.
"""

import logging
from dataclasses import dataclass, field

from sqlalchemy import text
from sqlalchemy.engine import Engine

logger = logging.getLogger(__name__)

# Objects of extensions (e.g. PostGIS' spatial_ref_sys) are left out: the upgrade does not alter them.
_PERMISSION_QUERY = text("""
WITH xplan_schema AS (
    SELECT relnamespace AS oid FROM pg_class WHERE oid = to_regclass('alembic_version')
), owners AS (
    SELECT c.relowner AS owner
    FROM pg_class c JOIN xplan_schema s ON c.relnamespace = s.oid
    WHERE c.relkind IN ('r', 'p')
      AND NOT EXISTS (SELECT 1 FROM pg_depend d
                      WHERE d.classid = 'pg_class'::regclass AND d.objid = c.oid AND d.deptype = 'e')
    UNION
    SELECT t.typowner
    FROM pg_type t JOIN xplan_schema s ON t.typnamespace = s.oid
    WHERE t.typtype = 'e'
      AND NOT EXISTS (SELECT 1 FROM pg_depend d
                      WHERE d.classid = 'pg_type'::regclass AND d.objid = t.oid AND d.deptype = 'e')
)
SELECT
    current_user,
    (SELECT has_schema_privilege(current_user, s.oid, 'CREATE') FROM xplan_schema s),
    ARRAY(SELECT DISTINCT pg_get_userbyid(o.owner) FROM owners o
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

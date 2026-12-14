# This file is part of Odoo. The COPYRIGHT file at the top level of
# this module contains the full copyright notices and license terms.
"""Remove placeholder modules left over from the 12.0 -> 16.0 migration.

l10n_ch_zip and web_widget_dropdown_dynamic only exist as empty
placeholders in dummy/. l10n_ch_zip still owns records of models that no
code defines any more (res.city.zip, res.city, res.better.zip), which
makes a normal uninstall fail with KeyError: 'res.city.zip'. Drop those
leftovers first, then mark both modules 'to remove': Odoo uninstalls them
in the same update, right after the end-migration scripts have run.

Safe to run more than once: every step checks before it acts.
"""
import logging

from odoo import SUPERUSER_ID, api

_logger = logging.getLogger(__name__)

PLACEHOLDER_MODULES = ("l10n_ch_zip", "web_widget_dropdown_dynamic")
ORPHAN_MODELS = ("res.city.zip", "res.city", "res.better.zip")
ORPHAN_FIELDS = (("res.company", "better_zip_id"),)


def _delete_xmlids(cr, model, ids):
    if ids:
        cr.execute(
            "DELETE FROM ir_model_data WHERE model = %s AND res_id = ANY(%s)",
            (model, list(ids)),
        )


def cleanup_orphans(env):
    cr = env.cr
    # only touch models that no loaded module defines
    models = tuple(m for m in ORPHAN_MODELS if m not in env.registry)
    if not models:
        return

    # records l10n_ch_zip created for models that no longer exist
    cr.execute(
        "DELETE FROM ir_model_data WHERE module = 'l10n_ch_zip' AND model IN %s",
        (models,),
    )
    _logger.info("removed %s orphan l10n_ch_zip records", cr.rowcount)

    # field definitions of, or pointing to, the orphan models
    cr.execute(
        "DELETE FROM ir_model_fields WHERE model IN %s OR relation IN %s RETURNING id",
        (models, models),
    )
    _delete_xmlids(cr, "ir.model.fields", [r[0] for r in cr.fetchall()])

    # the model definitions themselves
    cr.execute("DELETE FROM ir_model WHERE model IN %s RETURNING id", (models,))
    _delete_xmlids(cr, "ir.model", [r[0] for r in cr.fetchall()])

    for model in models:
        cr.execute(f'DROP TABLE IF EXISTS "{model.replace(".", "_")}" CASCADE')
    for model, field in ORPHAN_FIELDS:
        if field not in env[model]._fields:
            cr.execute(f'ALTER TABLE "{env[model]._table}" DROP COLUMN IF EXISTS "{field}"')


def remove_placeholder_assets(cr):
    # ir.asset records without an xmlid (converted from old asset views)
    # still load the placeholders' JS files; the uninstall does not remove
    # them, and once the module is gone every page fails with
    # "Unallowed to fetch files from addon web_widget_dropdown_dynamic"
    for module in PLACEHOLDER_MODULES:
        cr.execute("DELETE FROM ir_asset WHERE path LIKE %s", (f"/{module}/%",))
        if cr.rowcount:
            _logger.info("removed %s assets of %s", cr.rowcount, module)


def mark_placeholders_for_removal(env):
    modules = env["ir.module.module"].search(
        [("name", "in", PLACEHOLDER_MODULES), ("state", "in", ("installed", "to upgrade"))]
    )
    if modules:
        _logger.info("marking placeholder modules for removal: %s", modules.mapped("name"))
        modules.button_uninstall()


def migrate(cr, version):
    env = api.Environment(cr, SUPERUSER_ID, {})
    cleanup_orphans(env)
    remove_placeholder_assets(cr)
    mark_placeholders_for_removal(env)

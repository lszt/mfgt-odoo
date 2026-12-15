"""Re-enable views that the Odoo upgrade service disabled.

Before the module code is updated, the upgrade service validates every
non-standard view against the new standard views. Views that still carry
their Odoo 16 architecture fail that check and are deactivated. The module
update then loads the 19.0 architecture but leaves them inactive.
"""
import logging

from odoo import SUPERUSER_ID, api

_logger = logging.getLogger(__name__)

VIEWS = (
    "partner_firstname.view_partner_form",
    "mfgt_plane_management.mfgt_plane_management_form_view",
    "account_chart_update.view_update_multi_chart",
    "account_chart_update.res_config_settings_view_form",
)


def migrate(cr, version):
    env = api.Environment(cr, SUPERUSER_ID, {})
    for xmlid in VIEWS:
        view = env.ref(xmlid, raise_if_not_found=False)
        if not view or view.active:
            continue
        try:
            with cr.savepoint():
                view.active = True
                view.flush_recordset()
            _logger.info("Re-enabled view %s", xmlid)
        except Exception:
            _logger.exception("Could not re-enable view %s", xmlid)

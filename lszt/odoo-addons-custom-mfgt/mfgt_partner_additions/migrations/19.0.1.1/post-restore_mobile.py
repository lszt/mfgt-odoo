"""Restore contact mobile numbers after the upgrade from Odoo 16.

The 16.0 version of this module copied phone and mobile of every contact
with a mobile number into mfgt_partner_mobile_backup before the upgrade.
The upgrade service dropped res_partner.mobile; this module defines the
field again, and this fills it from the backup.

Where the upgrade moved the mobile number into an empty Phone, Phone is
set back to empty, so the number is not in both fields. The backup table
is kept.
"""
import logging

from odoo import SUPERUSER_ID, api

_logger = logging.getLogger(__name__)


def _digits(column):
    return f"regexp_replace(coalesce({column}, ''), '[^0-9]', '', 'g')"


def migrate(cr, version):
    cr.execute("SELECT to_regclass('mfgt_partner_mobile_backup')")
    if not cr.fetchone()[0]:
        _logger.warning(
            "No mfgt_partner_mobile_backup table: mobile numbers not restored"
        )
        return

    cr.execute(
        """
        UPDATE res_partner p
           SET mobile = b.mobile
          FROM mfgt_partner_mobile_backup b
         WHERE p.id = b.partner_id
           AND coalesce(p.mobile, '') = ''
        """
    )
    _logger.info("Restored the mobile numbers of %s contacts", cr.rowcount)

    # Contacts that only had a mobile number: the upgrade moved it into
    # Phone. Clear Phone through the ORM so phone_sanitized follows.
    cr.execute(
        f"""
        SELECT p.id
          FROM res_partner p
          JOIN mfgt_partner_mobile_backup b ON b.partner_id = p.id
         WHERE coalesce(b.phone, '') = ''
           AND {_digits('p.phone')} <> ''
           AND {_digits('p.phone')} = {_digits('b.mobile')}
        """
    )
    ids = [row[0] for row in cr.fetchall()]
    if ids:
        env = api.Environment(cr, SUPERUSER_ID, {"tracking_disable": True})
        env["res.partner"].browse(ids).write({"phone": False})
    _logger.info(
        "Cleared Phone of %s contacts that only had a mobile number", len(ids)
    )

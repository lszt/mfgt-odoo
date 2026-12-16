"""Back up contact mobile numbers before the upgrade to Odoo 19.

Odoo 19 has no mobile field on contacts: the upgrade service drops
res_partner.mobile and only logs the number in the chatter when the
contact also has a phone number. This copies phone and mobile of every
contact with a mobile number into mfgt_partner_mobile_backup, a table no
module owns, so the upgrade leaves it alone. The 19.0 version of this
module restores the numbers from it.

It lives in 0.0.0, so it runs on every update of this module: bump the
version right before the upgrade to refresh the backup.
"""
import logging

_logger = logging.getLogger(__name__)


def migrate(cr, version):
    cr.execute(
        """
        CREATE TABLE IF NOT EXISTS mfgt_partner_mobile_backup (
            partner_id integer PRIMARY KEY,
            phone varchar,
            mobile varchar NOT NULL,
            backed_up_at timestamp NOT NULL
        )
        """
    )
    cr.execute("DELETE FROM mfgt_partner_mobile_backup")
    cr.execute(
        """
        INSERT INTO mfgt_partner_mobile_backup (partner_id, phone, mobile, backed_up_at)
        SELECT id, phone, mobile, now() at time zone 'UTC'
          FROM res_partner
         WHERE coalesce(mobile, '') <> ''
        """
    )
    _logger.info("Backed up the mobile numbers of %s contacts", cr.rowcount)

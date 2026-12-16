# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models, fields


class ResPartner(models.Model):
    _inherit = 'res.partner'

    # Odoo 19 dropped res.partner.mobile; restored from the 16.0 backup,
    # see migrations/19.0.1.1
    mobile = fields.Char('Mobile')
    phone_company = fields.Char('Company Phone')
    email2 = fields.Char('Email 2')
    x_mfgt_member_number = fields.Char('MFGT Mitgliedernummer')
    x_mfgt_member_since = fields.Date('MFGT Mitglied seit')
    x_mfgt_member_until = fields.Date('MFGT Mitglied bis')

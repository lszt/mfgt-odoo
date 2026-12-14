# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models


class ResPartnerBank(models.Model):
    _inherit = 'res.partner.bank'

    # replace base's unique(sanitized_acc_number, partner_id) with a no-op
    # check, so the same account number can be stored more than once
    _unique_number = models.Constraint(
        'CHECK(true)',
        'Account Number must be unique',
    )

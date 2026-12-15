# This file is part of Odoo. The COPYRIGHT file at the top level of
# this module contains the full copyright notices and license terms.
{
    'name': 'Profile MFGT - Motorfluggruppe Thurgau',
    'version': '19.0.1.0.1',
    'author': 'Motorfluggruppe Thurgau MFGT',
    'category': 'Hidden',
    'website': 'https://www.mfgt.ch/',
    'license': 'AGPL-3',
    'summary': 'Installs everything the MFGT database uses',
    'depends': [
        # Swiss localisation
        'l10n_ch',
        'l10n_ch_reports',
        # accounting
        'account_accountant',
        'account_batch_payment',
        'account_iso20022',
        # sales, purchase, CRM
        'crm',
        'partnership',
        'sale_management',
        'sale_subscription',
        'purchase',
        'point_of_sale',
        'payment_custom',
        'payment_paypal',
        # inventory
        'stock',
        'stock_barcode',
        'product_expiry',
        # project, planning, HR
        'project',
        'project_forecast',
        'timesheet_grid',
        'planning',
        'hr_attendance',
        'hr_holidays',
        'hr_expense',
        'fleet',
        # website, events, marketing
        'website',
        'website_event',
        'mass_mailing',
        # tools
        'contacts',
        'calendar',
        'google_calendar',
        'auth_oauth',
        'sign',
        'web_studio',
        # OCA
        'account_chart_update',
        'partner_contact_birthdate',
        'partner_contact_personal_information_page',
        'partner_firstname',
        'partner_identification',
        # MFGT
        'mfgt_iso11649',
        'mfgt_partner_additions',
        'mfgt_plane_management',
    ],
    'data': [],
    'installable': True,
    'application': False,
}

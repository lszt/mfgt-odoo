{
    'name': 'MFGT MCP read-only access',
    'version': '16.0.1.0.0',
    'author': 'Motorfluggruppe Thurgau MFGT',
    'website': 'https://mfgt.ch',
    'category': 'Hidden',
    'license': 'AGPL-3',
    'summary': 'Access rights of the read-only user behind the odoo-mcp server',
    'description': """
Group "MCP read-only" for the Odoo user (mcp-readonly) that the odoo-mcp
server (lszt/infra, odoo-mcp/) reads Odoo with.

* read-only access to sales orders and their lines; invoices come from
  "Accounting: Read-only", which the user gets as well
* record rules that hide bank accounts, payments and HR data (incl. contracts) from members
  of the group, so even the user's API key alone cannot read them

Rules of a group only apply to its members: other users are not affected.
""",
    'depends': [
        'account',
        'sale',
        'hr',
        'hr_holidays',
        'hr_attendance',
        'hr_expense',
        'hr_contract',
    ],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
    ],
    'installable': True,
    'auto_install': False,
}

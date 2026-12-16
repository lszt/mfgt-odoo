from odoo import api, models

# Models hidden from members of "MCP read-only". Names differ between Odoo
# versions (16: hr.contract, hr.expense.sheet; 19: hr.version), so rules are
# only created for the models that exist in this database.
HIDDEN_MODELS = (
    "res.partner.bank",
    "account.payment",
    "hr.employee",
    "hr.employee.public",
    "hr.contract",
    "hr.version",
    "hr.leave",
    "hr.leave.allocation",
    "hr.attendance",
    "hr.expense",
    "hr.expense.sheet",
)


class ResGroups(models.Model):
    _inherit = "res.groups"

    @api.model
    def _mcp_readonly_hide_models(self):
        """Give the MCP read-only group a rule that matches nothing on each
        hidden model. Group rules only apply to the group's members and are
        combined with OR, so this hides the model from mcp-readonly and
        nobody else. Called from data on every install and update."""
        group = self.env.ref("mfgt_mcp_readonly.group_mcp_readonly")
        Rule = self.env["ir.rule"].sudo().with_context(active_test=False)
        for name in HIDDEN_MODELS:
            model = self.env["ir.model"].sudo().search([("model", "=", name)], limit=1)
            if not model:
                continue
            if Rule.search_count([("model_id", "=", model.id), ("groups", "in", group.ids)]):
                continue
            Rule.create({
                "name": "MCP read-only: hide %s" % name,
                "model_id": model.id,
                "groups": [(4, group.id)],
                "domain_force": "[(0, '=', 1)]",
            })

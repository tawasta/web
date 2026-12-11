from odoo import fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    company_logo_report_size = fields.Integer(
        string="Report Logo size",
        default="90",
    )

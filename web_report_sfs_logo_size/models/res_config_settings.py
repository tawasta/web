from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    company_logo_report_size = fields.Integer(
        string="Report Logo size",
        related="company_id.company_logo_report_size",
        readonly=False,
    )

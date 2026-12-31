from odoo import fields, models


class BaseDocumentLayoutInherit(models.TransientModel):
    _inherit = "base.document.layout"

    company_registry = fields.Char(related="company_id.company_registry", readonly=True)
    web_address_size = fields.Integer(
        related="company_id.web_address_size", readonly=True
    )
    report_hide_registered_office = fields.Boolean(
        related="company_id.report_hide_registered_office", readonly=True
    )
    report_hide_website = fields.Boolean(
        related="company_id.report_hide_website", readonly=True
    )

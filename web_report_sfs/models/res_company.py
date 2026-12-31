from odoo import fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    web_address_size = fields.Integer(string="Web address upper padding")
    report_hide_registered_office = fields.Boolean(string="Hide registered office")
    report_hide_website = fields.Boolean(string="Hide website")

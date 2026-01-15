from odoo import fields, models


class ResPartner(models.Model):
    _inherit = "res.partner"

    fcm_token = fields.Char(string="Firebase Messaging Token")
    fcm_device_type = fields.Selection(
        [
            ("android", "Android"),
            ("ios", "iOS"),
            ("web", "Web"),
        ],
        string="FCM Device Type",
    )


from datetime import datetime
from odoo import models, _


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    def action_test_notification(self):
        """Send a test desktop notification to the current user."""
        self.ensure_one()
        user = self.env.user

        # Create test notification data
        test_title = _("Test Customer - %s") % datetime.now().strftime("%Y-%m-%d")
        test_body = _("Test Order Items - 10 units")

        # Use the same notification method as sale orders
        # Create a temporary sale.order record to access the method
        SaleOrder = self.env["sale.order"]
        temp_order = SaleOrder.new({})  # Create in-memory record
        temp_order._send_desktop_notification(user, test_title, test_body)

        # Return success message
        return {
            "type": "ir.actions.client",
            "tag": "display_notification",
            "params": {
                "title": _("Test Notification Sent"),
                "message": _(
                    "A test notification has been sent to your account. "
                    "Check your browser desktop notifications and mobile device (if configured)."
                ),
                "type": "success",
                "sticky": False,
            },
        }

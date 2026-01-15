from odoo import api, models, _


class SaleOrder(models.Model):
    _inherit = "sale.order"

    def action_confirm(self):
        """Confirm quotation(s) then send desktop/mobile notifications."""
        res = super().action_confirm()
        for order in self:
            order._notify_confirmation_desktop()
        return res

    def _notify_confirmation_desktop(self):
        """Prepare and send notifications for a confirmed order."""
        self.ensure_one()

        # Compute total ordered quantity across all non-display lines
        total_qty = sum(
            line.product_uom_qty
            for line in self.order_line
            if not line.display_type
        )

        validity_str = (
            self.validity_date.strftime("%Y-%m-%d")
            if self.validity_date
            else _("N/A")
        )

        # 1) Notify salesperson (user_id)
        if self.user_id:
            title_user = f"{self.partner_id.name or ''} - {validity_str}"
            body_user = _(
                "%(product)s - %(qty)s",
                product=_("Order Items"),
                qty=total_qty,
            )
            self._send_desktop_notification(self.user_id, title_user, body_user)

        # 2) Notify customer (partner_id)
        if self.partner_id:
            title_partner = f"{self.company_id.name or ''} - {validity_str}"
            body_partner = _(
                "%(product)s - %(qty)s",
                product=_("Order Items"),
                qty=total_qty,
            )
            self._send_desktop_notification(self.partner_id, title_partner, body_partner)

    @api.model
    def _get_fcm_server_key(self):
        """Return Firebase server key from system parameters, if configured."""
        icp = self.env["ir.config_parameter"].sudo()
        return icp.get_param("sale_desktop_notify.firebase_server_key")

    def _send_desktop_notification(self, target, title, body):
        """Send a desktop notification to a user or partner.

        This method:
        - pushes an in-app/bus notification to the target partner
        - optionally triggers Firebase push notification using stored FCM tokens

        :param target: res.users or res.partner record
        :param title: notification title
        :param body: notification body
        """
        partner = None
        user_token = None
        partner_token = None

        Users = self.env["res.users"]
        Partners = self.env["res.partner"]

        if isinstance(target, Users.__class__):
            # target is a recordset; check its model name instead
            if target._name == "res.users":
                partner = target.partner_id
                user_token = target.fcm_token
        elif isinstance(target, Partners.__class__):
            if target._name == "res.partner":
                partner = target
                partner_token = target.fcm_token

        # Fallback: if a res.users recordset was passed directly
        if not partner and getattr(target, "_name", None) == "res.users":
            partner = target.partner_id
            user_token = target.fcm_token
        if not partner and getattr(target, "_name", None) == "res.partner":
            partner = target
            partner_token = target.fcm_token

        # In-app / browser desktop notification via bus
        if partner:
            payload = {
                "title": title,
                "body": body,
                "partner_id": partner.id,
            }
            self.env["bus.bus"]._sendone(
                partner,
                "desktop_notification",
                payload,
            )

        # Mobile push via Firebase (if configured and token available)
        server_key = self._get_fcm_server_key()
        token = user_token or partner_token
        if server_key and token:
            self._send_fcm_push(server_key, token, title, body)

    def _send_fcm_push(self, server_key, token, title, body):
        """Send a push notification via Firebase Cloud Messaging."""
        try:
            import requests
        except ImportError:  # pragma: no cover - optional dependency
            return

        headers = {
            "Authorization": f"key={server_key}",
            "Content-Type": "application/json",
        }
        data = {
            "to": token,
            "notification": {
                "title": title,
                "body": body,
            },
        }
        url = "https://fcm.googleapis.com/fcm/send"
        try:
            requests.post(url, json=data, headers=headers, timeout=5)
        except Exception:
            # We intentionally do not crash the business flow on push errors.
            return


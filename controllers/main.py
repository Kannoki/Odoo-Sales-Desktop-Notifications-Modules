from odoo import http
from odoo.http import request


class SaleDesktopNotifyController(http.Controller):

    @http.route(
        "/sale_desktop_notify/save_fcm_token",
        type="json",
        auth="user",
        methods=["POST"],
        csrf=False,
    )
    def save_fcm_token(self, token, device_type="web", **_kwargs):
        """Store the FCM token on the current user."""
        user = request.env.user.sudo()
        user.write({
            "fcm_token": token,
            "fcm_device_type": device_type,
        })
        return {"status": "ok"}


# pylint: disable=missing-docstring

{
    "name": "Sales Desktop Notifications",
    "summary": "Send desktop and mobile notifications when sales orders are confirmed.",
    "version": "18.0.1.0.1",
    "category": "Sales/Sales",
    "license": "LGPL-3",
    "author": "Kannoki",
    "website": "https://github.com/Kannoki",
    "depends": ["base", "sale", "bus", "web"],  
    "data": [
        "data/ir_config_parameter.xml",
        "views/res_users_views.xml",
        "views/res_partner_views.xml",
        "views/res_config_settings_views.xml",
    ],
    "images": [
        "sale_desktop_notify/static/description/firebase.png",
    ],  
    "assets": {
        "web.assets_backend": [
            "sale_desktop_notify/static/src/js/notification_service.js",
            "sale_desktop_notify/static/src/js/firebase_messaging.js",
        ],
    },
    "installable": True,
    "application": False,
}


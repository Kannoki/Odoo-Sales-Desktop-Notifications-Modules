/** @odoo-module **/

import { registry } from "@web/core/registry";

function showDesktopNotification(title, body) {
    if (!("Notification" in window)) {
        return;
    }
    if (Notification.permission === "granted") {
        new Notification(title, {
            body,
            icon: "/web/static/img/favicon.ico",
        });
    } else if (Notification.permission !== "denied") {
        Notification.requestPermission().then((permission) => {
            if (permission === "granted") {
                new Notification(title, {
                    body,
                    icon: "/web/static/img/favicon.ico",
                });
            }
        });
    }
}

export const saleDesktopNotifyService = {
    dependencies: ["bus_service"],

    /**
     * @param {import("@web/env").OdooEnv} env
     * @param {{ bus_service: any }} services
     */
    start(env, { bus_service }) {
        // Listen to notifications of type "desktop_notification" sent via bus.bus
        bus_service.subscribe("desktop_notification", (payload) => {
            if (!payload || !payload.title || !payload.body) {
                return;
            }
            showDesktopNotification(payload.title, payload.body);
        });

        // Ensure the bus service is started
        bus_service.start();
    },
};

registry.category("services").add("saleDesktopNotify", saleDesktopNotifyService);



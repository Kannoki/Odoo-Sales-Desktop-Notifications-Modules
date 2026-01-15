/* global importScripts, firebase */

// Service worker for Firebase Cloud Messaging (web push)

importScripts("https://www.gstatic.com/firebasejs/9.22.0/firebase-app-compat.js");
importScripts("https://www.gstatic.com/firebasejs/9.22.0/firebase-messaging-compat.js");

firebase.initializeApp({

  });

const messaging = firebase.messaging();

messaging.onBackgroundMessage(function (payload) {
    const notificationTitle = payload.notification?.title || "Sale notification";
    const notificationOptions = {
        body: payload.notification?.body || "",
        icon: "/web/static/img/favicon.ico",
    };
    self.registration.showNotification(notificationTitle, notificationOptions);
});


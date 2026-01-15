/** @odoo-module **/

// Skeleton Firebase integration for web; fill with your actual config.

  const firebaseConfig = {

  };
async function loadFirebaseScripts() {
    if (window.firebase && window.firebase.messaging) {
        return;
    }
    await new Promise((resolve, reject) => {
        const script = document.createElement("script");
        script.src = "https://www.gstatic.com/firebasejs/9.22.0/firebase-app-compat.js";
        script.onload = resolve;
        script.onerror = reject;
        document.head.appendChild(script);
    });
    await new Promise((resolve, reject) => {
        const script = document.createElement("script");
        script.src = "https://www.gstatic.com/firebasejs/9.22.0/firebase-messaging-compat.js";
        script.onload = resolve;
        script.onerror = reject;
        document.head.appendChild(script);
    });
}

async function initFirebaseMessaging() {
    try {
        await loadFirebaseScripts();
        if (!window.firebase?.apps?.length) {
            window.firebase.initializeApp(firebaseConfig);
        }
        const messaging = window.firebase.messaging();

        // Request permission and get token
        const permission = await Notification.requestPermission();
        if (permission !== "granted") {
            return;
        }
        const token = await messaging.getToken();
        if (!token) {
            return;
        }

        // Send token to backend to store on the current user
        await fetch("/sale_desktop_notify/save_fcm_token", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({
                token,
                device_type: "web",
            }),
        });
    } catch (_e) {
        // Silently ignore client-side errors; do not block UI
    }
}

// Initialize on page load
if (document.readyState === "complete") {
    initFirebaseMessaging();
} else {
    window.addEventListener("load", initFirebaseMessaging);
}


/**
 * Toast Notifications — Displays toast messages for user feedback.
 *
 * Usage (JavaScript):
 *   window.showToast('Item saved successfully', 'success');
 *   window.showToast('Something went wrong', 'error');
 *   window.showToast('Please wait...', 'info');
 *
 * Usage (HX-Trigger response header from server):
 *   response.headers["HX-Trigger"] = json.dumps({
 *       "showToast": {"message": "Saved!", "type": "success"}
 *   })
 *
 * Types: success (green), error (red), info (blue), warning (amber)
 */
(function() {
    function showToast(message, type, duration) {
        type = type || 'info';
        duration = duration || 3000;

        var container = document.getElementById('toast-container');
        if (!container) return;
        // Toasts stack inside the container (components/toast.html), so
        // several at once sit one above another.

        var toast = document.createElement('div');
        toast.className = 'toast toast-' + type;
        toast.textContent = message;
        container.appendChild(toast);

        setTimeout(function() {
            toast.classList.add('is-leaving');
            toast.addEventListener('transitionend', function() { toast.remove(); }, { once: true });
            // No transition runs with reduced motion: remove it then too.
            if (getComputedStyle(toast).transitionDuration === '0s') toast.remove();
        }, duration);
    }

    // Expose globally
    window.showToast = showToast;

    // Listen for HX-Trigger events from server
    document.body.addEventListener('htmx:afterRequest', function(evt) {
        var trigger = evt.detail.xhr && evt.detail.xhr.getResponseHeader('HX-Trigger');
        if (trigger) {
            try {
                var data = JSON.parse(trigger);
                if (data.showToast) {
                    showToast(data.showToast.message, data.showToast.type || 'success');
                }
            } catch (e) {}
        }
    });

    // Show pending toast from server redirect (data stored in hidden div)
    document.addEventListener('DOMContentLoaded', function() {
        var el = document.getElementById('pending-toast-data');
        if (el && el.dataset.message) {
            // Removed once shown, so nothing else shows it a second time.
            el.remove();
            showToast(el.dataset.message, el.dataset.type || 'info');
        }
    });
})();

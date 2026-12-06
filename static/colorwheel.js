// Color wheel: updates the rot/gruen/blau sliders from a hue/saturation wheel.
// The white (weiss) channel stays manual. Form field names match the Flask POST handler.

(function () {
    var wheel = document.getElementById('colorwheel');
    var indicator = document.getElementById('wheel-indicator');
    var preview = document.getElementById('color-preview');
    var rot = document.getElementById('rot');
    var gruen = document.getElementById('gruen');
    var blau = document.getElementById('blau');

    if (!wheel || !indicator || !rot || !gruen || !blau) {
        return;
    }

    function hsvToRgb(h, s, v) {
        // h: 0-360, s: 0-1, v: 0-1 -> [r, g, b] each 0-255
        var c = v * s;
        var x = c * (1 - Math.abs(((h / 60) % 2) - 1));
        var m = v - c;
        var r, g, b;
        if (h < 60)       { r = c; g = x; b = 0; }
        else if (h < 120) { r = x; g = c; b = 0; }
        else if (h < 180) { r = 0; g = c; b = x; }
        else if (h < 240) { r = 0; g = x; b = c; }
        else if (h < 300) { r = x; g = 0; b = c; }
        else              { r = c; g = 0; b = x; }
        return [
            Math.round((r + m) * 255),
            Math.round((g + m) * 255),
            Math.round((b + m) * 255)
        ];
    }

    function setColorFromWheel(clientX, clientY) {
        var rect = wheel.getBoundingClientRect();
        var cx = rect.left + rect.width / 2;
        var cy = rect.top + rect.height / 2;
        var dx = clientX - cx;
        var dy = clientY - cy;
        var radius = Math.min(Math.hypot(dx, dy), rect.width / 2);
        var angle = Math.atan2(dy, dx) * 180 / Math.PI;
        if (angle < 0) {
            angle += 360;
        }
        // conic-gradient starts at 12 o'clock, atan2 measures 0 at 3 o'clock
        var hue = (angle + 90) % 360;
        var sat = radius / (rect.width / 2);

        var rgb = hsvToRgb(hue, sat, 1);
        rot.value = rgb[0];
        gruen.value = rgb[1];
        blau.value = rgb[2];

        var px = cx + Math.cos(angle * Math.PI / 180) * radius - rect.left;
        var py = cy + Math.sin(angle * Math.PI / 180) * radius - rect.top;
        indicator.style.left = px + 'px';
        indicator.style.top = py + 'px';
        indicator.style.background = 'rgb(' + rgb.join(',') + ')';

        if (preview) {
            preview.style.background = 'rgb(' + rgb.join(',') + ')';
        }
    }

    var dragging = false;
    wheel.addEventListener('pointerdown', function (e) {
        dragging = true;
        wheel.setPointerCapture(e.pointerId);
        setColorFromWheel(e.clientX, e.clientY);
        scheduleSend();
    });
    wheel.addEventListener('pointermove', function (e) {
        if (dragging) {
            setColorFromWheel(e.clientX, e.clientY);
            scheduleSend();
        }
    });
    wheel.addEventListener('pointerup', function () {
        dragging = false;
    });
    wheel.addEventListener('pointercancel', function () {
        dragging = false;
    });

    // Live update: moving the pointer or scrolling on the wheel sends the
    // current color to the selected group without pressing submit. Storage
    // stays on submit: Speicheraufruf/Speicherplatz are sent as 1000 (do nothing).
    var weiss = document.getElementById('weiß');

    function sendColorToGroup() {
        var group = document.querySelector('input[name="Gruppe"]:checked');
        if (!group || !weiss) {
            return;
        }
        var body = new URLSearchParams({
            rot: rot.value,
            gruen: gruen.value,
            blau: blau.value,
            weiss: weiss.value,
            Gruppe: group.value,
            Speicheraufruf: '1000',
            Speicherplatz: '1000'
        });
        fetch('/', {
            method: 'POST',
            body: body
        }).catch(function () { /* LED server unreachable, ignore */ });
    }

    var sendTimer = null;
    function scheduleSend() {
        if (sendTimer) {
            clearTimeout(sendTimer);
        }
        sendTimer = setTimeout(sendColorToGroup, 150);
    }
    wheel.addEventListener('wheel', function (e) {
        e.preventDefault();
        scheduleSend();
    }, { passive: false });
})();

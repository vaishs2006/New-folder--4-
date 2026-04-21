<!DOCTYPE html>
<html>
<head>
    <title>Smart Intrusion Detection System</title>
    <style>
        body {
            background-color: #ADD8E6;
            font-family: Arial;
            text-align: center;
            padding-top: 30px;
        }
        .box {
            background: white;
            padding: 20px;
            border-radius: 10px;
            width: 300px;
            margin: auto;
            box-shadow: 0px 0px 10px gray;
        }
        h2 {
            margin-bottom: 20px;
        }
        p {
            font-size: 18px;
        }
    </style>
</head>
<body>

<div class="box">
    <h2>🔐 Behavior Monitor Dashboard</h2>

    <p id="typing">Typing Speed: 0</p>
    <p id="mouse">Mouse Clicks: 0</p>
    <p id="apps">Running Apps: 0</p>

    <p id="status"><b>Status: Monitoring...</b></p>
</div>

<script>
    let keystrokes = 0;
    let mouseClicks = 0;
    let startTime = Date.now();

    const MIN_TYPING_SPEED = 1;
    const MAX_TYPING_SPEED = 8;
    const MAX_MOUSE_CLICKS = 20;
    const MAX_APPS = 15;

    // Detect key presses
    document.addEventListener("keydown", () => {
        keystrokes++;
    });

    // Detect mouse clicks
    document.addEventListener("click", () => {
        mouseClicks++;
    });

    function updateUI() {
        let elapsedTime = (Date.now() - startTime) / 1000;
        let typingSpeed = keystrokes / elapsedTime;

        // Fake running apps (since browser can't access real ones)
        let runningApps = Math.floor(Math.random() * 20);

        document.getElementById("typing").innerText =
            "Typing Speed: " + typingSpeed.toFixed(2) + " keys/sec";

        document.getElementById("mouse").innerText =
            "Mouse Clicks: " + mouseClicks;

        document.getElementById("apps").innerText =
            "Running Apps: " + runningApps;

        // Detection logic
        if (
            typingSpeed < MIN_TYPING_SPEED ||
            typingSpeed > MAX_TYPING_SPEED ||
            mouseClicks > MAX_MOUSE_CLICKS ||
            runningApps > MAX_APPS
        ) {
            document.getElementById("status").innerHTML =
                "<b style='color:red'>⚠️ ALERT: Unusual Behavior</b>";
        } else {
            document.getElementById("status").innerHTML =
                "<b style='color:green'>✅ Normal Behavior</b>";
        }

        // Reset every 10 sec
        if (elapsedTime >= 10) {
            keystrokes = 0;
            mouseClicks = 0;
            startTime = Date.now();
        }
    }

    setInterval(updateUI, 1000);
</script>

</body>
</html>
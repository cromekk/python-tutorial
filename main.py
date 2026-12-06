import os
import time
import threading
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler

START_TIME = time.time()

# Put your YouTube channel link here
YOUTUBE_URL = "https://youtube.com/@YOUR_CHANNEL"

HTML_PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>24/7 Python Server</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      min-height: 100vh;
      background: #0f0f0f;
      color: #ffffff;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 36px;
      padding: 24px;
    }
    .buttons {
      display: flex;
      gap: 20px;
      flex-wrap: wrap;
      justify-content: center;
    }
    .btn {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 14px;
      padding: 22px 44px;
      border-radius: 999px;
      font-size: 1.75rem;
      font-weight: 800;
      letter-spacing: -0.02em;
      border: none;
      cursor: pointer;
      text-decoration: none;
      transition: transform 0.12s ease, background 0.15s ease, box-shadow 0.15s ease;
    }
    .btn:hover { transform: scale(1.04); }
    .btn:active { transform: scale(0.97); }
    .btn svg { width: 32px; height: 32px; fill: currentColor; }

    .btn-sub {
      background: #ff0000;
      color: #ffffff;
      box-shadow: 0 10px 35px rgba(255, 0, 0, 0.35);
    }
    .btn-sub:hover { background: #e60000; }

    .btn-like {
      background: #272727;
      color: #ffffff;
      border: 2px solid #3f3f3f;
    }
    .btn-like:hover { background: #333333; }
    .btn-like.liked {
      background: #ffffff;
      color: #0f0f0f;
      border-color: #ffffff;
      box-shadow: 0 10px 35px rgba(255, 255, 255, 0.2);
    }

    .uptime {
      display: inline-flex;
      align-items: center;
      gap: 10px;
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
      font-size: 1.15rem;
      color: #a1a1aa;
      background: #18181b;
      border: 1px solid #27272a;
      padding: 10px 20px;
      border-radius: 999px;
    }
    .dot {
      width: 10px;
      height: 10px;
      border-radius: 50%;
      background: #22c55e;
      box-shadow: 0 0 10px #22c55e;
    }
    #timer { color: #ffffff; font-weight: 700; }
  </style>
</head>
<body>
  <div class="buttons">
    <a class="btn btn-sub" href="__YOUTUBE_URL__" target="_blank" rel="noopener">
      <svg viewBox="0 0 24 24"><path d="M23.5 6.2a3 3 0 0 0-2.1-2.1C19.5 3.5 12 3.5 12 3.5s-7.5 0-9.4.6A3 3 0 0 0 .5 6.2 31.4 31.4 0 0 0 0 12a31.4 31.4 0 0 0 .5 5.8 3 3 0 0 0 2.1 2.1c1.9.6 9.4.6 9.4.6s7.5 0 9.4-.6a3 3 0 0 0 2.1-2.1A31.4 31.4 0 0 0 24 12a31.4 31.4 0 0 0-.5-5.8zM9.6 15.6V8.4l6.3 3.6-6.3 3.6z"/></svg>
      SUBSCRIBE
    </a>

    <button class="btn btn-like" id="likeBtn" onclick="toggleLike()">
      <svg viewBox="0 0 24 24"><path d="M2 21h4V9H2v12zm20-11c0-1.1-.9-2-2-2h-6.31l.95-4.57.03-.32c0-.41-.17-.79-.44-1.06L13.17 1 7.59 6.59C7.22 6.95 7 7.45 7 8v10c0 1.1.9 2 2 2h9c.83 0 1.54-.5 1.84-1.22l3.02-7.05c.09-.23.14-.47.14-.73v-2z"/></svg>
      <span id="likeText">LIKE</span>
    </button>
  </div>

  <div class="uptime">
    <span class="dot"></span>
    <span>Server Uptime:</span>
    <span id="timer">00:00:00</span>
  </div>

  <script>
    let secs = __UPTIME_SECONDS__;
    const pad = (n) => String(n).padStart(2, "0");

    function updateTimer() {
      const h = Math.floor(secs / 3600);
      const m = Math.floor((secs % 3600) / 60);
      const s = secs % 60;
      document.getElementById("timer").textContent = `${pad(h)}:${pad(m)}:${pad(s)}`;
    }
    updateTimer();
    setInterval(() => { secs++; updateTimer(); }, 1000);

    function toggleLike() {
      const btn = document.getElementById("likeBtn");
      const liked = btn.classList.toggle("liked");
      document.getElementById("likeText").textContent = liked ? "LIKED" : "LIKE";
    }
  </script>
</body>
</html>
"""

class WebHandler(BaseHTTPRequestHandler):
    def do_HEAD(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()

    def do_GET(self):
        uptime_seconds = int(time.time() - START_TIME)
        page = (
            HTML_PAGE
            .replace("__UPTIME_SECONDS__", str(uptime_seconds))
            .replace("__YOUTUBE_URL__", YOUTUBE_URL)
        )
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(page.encode("utf-8"))

def start_server():
    port = int(os.environ.get("PORT", 10000))
    print(f"Server running on port {port}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", port), WebHandler).serve_forever()

def run_script():
    while True:
        print("Python script running 24/7...", flush=True)
        time.sleep(60)

if __name__ == "__main__":
    threading.Thread(target=start_server, daemon=True).start()
    run_script()

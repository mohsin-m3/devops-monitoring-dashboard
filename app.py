from flask import Flask, render_template, jsonify
import psutil
import time
import platform
import socket

app = Flask(__name__)

start_time = time.time()
request_count = 0

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/stats")
def stats():
    global request_count
    request_count += 1

    uptime = int(time.time() - start_time)

    return jsonify({
        "uptime": uptime,
        "cpu": psutil.cpu_percent(interval=0.1),
        "memory": psutil.virtual_memory().percent,
        "requests": request_count,
        "hostname": socket.gethostname(),
        "system": platform.system(),
        "platform": platform.platform()
    })

@app.route("/health")
def health():
    return {"status": "OK"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

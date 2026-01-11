from flask import Flask, render_template, request, jsonify
from multiprocessing import Manager, Lock, freeze_support

app = Flask(__name__)

# DO NOT create Manager here ❌

def create_shared_memory():
    global shared_data, mutex
    manager = Manager()
    shared_data = manager.dict({"good": 0, "average": 0, "poor": 0})
    mutex = Lock()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():
    fb = request.json["feedback"]

    mutex.acquire()
    shared_data[fb] += 1
    mutex.release()

    return jsonify({"status": "ok"})

@app.route("/counts")
def counts():
    mutex.acquire()
    data = dict(shared_data)
    mutex.release()
    return jsonify(data)

if __name__ == "__main__":
    freeze_support()           # 🔥 WINDOWS FIX
    create_shared_memory()     # Create shared memory AFTER bootstrap
    app.run(debug=True)

from flask import Flask, render_template, request, jsonify
import subprocess
import threading
import os

app = Flask(__name__, template_folder="templates")

def run_tests(test_path="tests/"):
    # Run pytest on a specific file or folder
    subprocess.run(["pytest", test_path])

@app.route("/")
def home():
    # List available test files dynamically
    test_dir = "tests/web"
    files = [f for f in os.listdir(test_dir) if f.startswith("test_") and f.endswith(".py")]
    return render_template("index.html", test_files=files)

@app.route("/run", methods=["POST"])
def run():
    test_file = request.form.get("test_file", "tests/")
    test_path = os.path.join("tests/web", test_file)
    threading.Thread(target=run_tests, args=(test_path,), daemon=True).start()
    return jsonify({"message": f"Tests started for {test_file}"})

if __name__ == "__main__":
    app.run(debug=True, port=5000)

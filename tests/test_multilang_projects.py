from __future__ import annotations

import subprocess
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(cmd: list[str]) -> str:
    result = subprocess.run(cmd, cwd=ROOT, check=True, text=True, capture_output=True)
    return result.stdout.strip()


class _Handler(BaseHTTPRequestHandler):
    def do_GET(self):  # noqa: N802
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"ok")

    def log_message(self, format, *args):  # noqa: A003
        return


def test_python_adventure_win():
    out = run([
        "python3",
        "projects/python-macera-oyunu/adventure_game.py",
        "--lang",
        "en",
        "--path",
        "left,right",
    ])
    assert "You win" in out


def test_node_task_planner_summary():
    data = ROOT / "projects/js-gorev-planlayici/tasks.json"
    if data.exists():
        data.unlink()
    run(["node", "projects/js-gorev-planlayici/task_planner.mjs", "add", "test task", "high"])
    out = run(["node", "projects/js-gorev-planlayici/task_planner.mjs", "summary"])
    assert "Total:1" in out


def test_go_api_monitor_output_localhost():
    server = HTTPServer(("127.0.0.1", 0), _Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        url = f"http://127.0.0.1:{server.server_port}"
        out = run(["go", "run", "projects/go-api-gozlemci/main.go", url])
    finally:
        server.shutdown()
        thread.join(timeout=2)

    assert f'"url": "{url}"' in out
    assert '"statusCode": 200' in out


def test_java_library_list():
    run(["javac", "projects/java-kutuphane-cli/LibraryApp.java"])
    out = run(["java", "-cp", "projects/java-kutuphane-cli", "LibraryApp", "list"])
    assert "Clean Code" in out


def test_java_library_borrow_with_spaces():
    run(["javac", "projects/java-kutuphane-cli/LibraryApp.java"])
    out = run(["java", "-cp", "projects/java-kutuphane-cli", "LibraryApp", "borrow", "Clean", "Code"])
    assert "Borrowed: Clean Code" in out

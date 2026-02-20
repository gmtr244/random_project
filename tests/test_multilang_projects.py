from __future__ import annotations

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(cmd: list[str]) -> str:
    result = subprocess.run(cmd, cwd=ROOT, check=True, text=True, capture_output=True)
    return result.stdout.strip()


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
    run(["node", "projects/js-gorev-planlayici/task_planner.mjs", "add", "test-task", "high"])
    out = run(["node", "projects/js-gorev-planlayici/task_planner.mjs", "summary"])
    assert "Total:1" in out


def test_go_api_monitor_output():
    out = run(["go", "run", "projects/go-api-gozlemci/main.go", "https://example.com"])
    assert '"url": "https://example.com"' in out


def test_java_library_list():
    run(["javac", "projects/java-kutuphane-cli/LibraryApp.java"])
    out = run(["java", "-cp", "projects/java-kutuphane-cli", "LibraryApp", "list"])
    assert "Clean Code" in out

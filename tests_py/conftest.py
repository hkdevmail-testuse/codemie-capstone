import os
import subprocess
import sys
import time
from dataclasses import dataclass

import pytest
import requests


@dataclass(frozen=True)
class AppConfig:
    base_url: str


@pytest.fixture(scope="session")
def app_config() -> AppConfig:
    base_url = os.environ.get("BASE_URL", "http://127.0.0.1:5000")
    return AppConfig(base_url=base_url)


def _wait_for_http(url: str, timeout_s: int = 30) -> None:
    start = time.time()
    last_err: Exception | None = None
    while time.time() - start < timeout_s:
        try:
            r = requests.get(url, timeout=2)
            if r.status_code < 500:
                return
        except Exception as e:  # noqa: BLE001
            last_err = e
        time.sleep(0.5)
    raise RuntimeError(f"App did not become ready at {url}. Last error: {last_err}")


@pytest.fixture(scope="session", autouse=True)
def run_flask_app() -> None:
    """Start the Flask app for local test execution.

    If BASE_URL is set, assumes app is already running and does not start a local process.
    """
    if os.environ.get("BASE_URL"):
        return

    env = os.environ.copy()
    env.setdefault("PORT", "5000")

    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    src_dir = os.path.join(project_root, "src")

    # Use dedicated DB for test run to avoid polluting local budget.db
    env.setdefault("EXPENSE_TRACKER_DB", os.path.join(project_root, "test-budget.db"))

    proc = subprocess.Popen(
        [sys.executable, "app.py"],
        cwd=src_dir,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )

    try:
        _wait_for_http("http://127.0.0.1:5000/")
        yield
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()

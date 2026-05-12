"""
Backend API test placeholder.

This repository snapshot currently contains no FastAPI backend implementation under
`habit_tracker_backend/`, so meaningful API tests cannot be authored yet.

Once the backend exists (e.g., `main.py` exposing a FastAPI `app` with routes),
replace this file with real pytest tests that use FastAPI's TestClient.
"""

import pytest


def test_backend_source_code_is_present() -> None:
    """
    This test intentionally fails until backend source code is added.

    It acts as a CI guardrail: we should not silently report a passing test suite
    when the backend/API code we were asked to test is missing from the repo.
    """
    pytest.fail(
        "No backend source code found under `habit_tracker_backend/` in this repo snapshot. "
        "Add the FastAPI backend implementation files (e.g., `main.py`, routers, models) "
        "so we can create meaningful API tests."
    )

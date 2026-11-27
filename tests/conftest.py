"""Общие фикстуры: API-клиент и загрузчик JSON-схем."""
import json
from pathlib import Path

import pytest

from api.client import ApiClient

SCHEMAS_DIR = Path(__file__).resolve().parent.parent / "schemas"


@pytest.fixture
def api() -> ApiClient:
    return ApiClient()


@pytest.fixture
def load_schema():
    def _load(name: str) -> dict:
        with open(SCHEMAS_DIR / f"{name}.json", encoding="utf-8") as f:
            return json.load(f)
    return _load

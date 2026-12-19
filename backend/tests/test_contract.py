"""Testes de contrato: garantem que o código adere à spec (openapi.yaml)."""

from pathlib import Path

import yaml

from app.main import app

CONTRACT_PATH = Path(__file__).resolve().parents[2] / "openapi.yaml"


def load_contract() -> dict:
    with open(CONTRACT_PATH, encoding="utf-8") as f:
        return yaml.safe_load(f)


def _operation_ids(spec: dict) -> set[str]:
    ids = set()
    for path_item in spec["paths"].values():
        for method, op in path_item.items():
            if method in {"get", "post", "put", "delete", "patch"} and "operationId" in op:
                ids.add(op["operationId"])
    return ids


def test_contract_is_valid_openapi():
    contract = load_contract()
    assert contract["openapi"].startswith("3.0")
    assert contract["info"]["title"] == "Task Manager API"
    assert "/tasks" in contract["paths"]
    assert "Task" in contract["components"]["schemas"]


def test_generated_openapi_has_same_paths_as_contract():
    contract = load_contract()
    generated = app.openapi()
    assert set(generated["paths"]) == set(contract["paths"])


def test_generated_openapi_has_same_operations_as_contract():
    contract = load_contract()
    generated = app.openapi()
    assert _operation_ids(generated) == _operation_ids(contract)

from fastapi.testclient import TestClient


def create_sample(client: TestClient, code: str = "SG-001", weight: float = 12.5) -> dict[str, object]:
    response = client.post(
        "/samples",
        json={"sample_code": code, "weight": weight, "operator": "Ivan Petrov"},
    )
    assert response.status_code == 201
    return response.json()


def test_create_sample(client: TestClient) -> None:
    payload = create_sample(client)

    assert payload["id"] == 1
    assert payload["sample_code"] == "SG-001"
    assert payload["weight"] == 12.5
    assert payload["operator"] == "Ivan Petrov"
    assert payload["status"] == "created"
    assert payload["created_at"]


def test_create_sample_with_negative_weight_returns_validation_error(client: TestClient) -> None:
    response = client.post(
        "/samples",
        json={"sample_code": "SG-NEG", "weight": -1, "operator": "Ivan Petrov"},
    )

    assert response.status_code == 422


def test_create_sample_with_blank_code_returns_validation_error(client: TestClient) -> None:
    response = client.post(
        "/samples",
        json={"sample_code": "   ", "weight": 10, "operator": "Ivan Petrov"},
    )

    assert response.status_code == 422


def test_list_samples(client: TestClient) -> None:
    create_sample(client, code="SG-001")
    create_sample(client, code="SG-002", weight=14.0)

    response = client.get("/samples")

    assert response.status_code == 200
    assert [item["sample_code"] for item in response.json()] == ["SG-001", "SG-002"]


def test_get_sample_by_id(client: TestClient) -> None:
    sample = create_sample(client, code="SG-GET")

    response = client.get(f"/samples/{sample['id']}")

    assert response.status_code == 200
    assert response.json()["sample_code"] == "SG-GET"


def test_update_sample_status(client: TestClient) -> None:
    sample = create_sample(client)

    response = client.patch(f"/samples/{sample['id']}/status", json={"status": "approved"})

    assert response.status_code == 200
    assert response.json()["status"] == "approved"


def test_summary_report(client: TestClient) -> None:
    first = create_sample(client, code="SG-001", weight=10.0)
    create_sample(client, code="SG-002", weight=20.0)
    client.patch(f"/samples/{first['id']}/status", json={"status": "measured"})

    response = client.get("/reports/summary")

    assert response.status_code == 200
    payload = response.json()
    assert payload["total_count"] == 2
    assert payload["average_weight"] == 15.0
    assert payload["min_weight"] == 10.0
    assert payload["max_weight"] == 20.0
    assert payload["count_by_status"] == {
        "created": 1,
        "measured": 1,
        "approved": 0,
        "rejected": 0,
    }

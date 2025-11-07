import pytest
from unittest.mock import patch
from app import create_app


@pytest.fixture
def client():
    # ... (rest of your client fixture)
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


# --- Your PLM-9 Tests ---

@patch("app.routes.dashboard.check_for_system_errors")
def test_dashboard_shows_alert_on_error(mock_check_errors, client):
    # ... (rest of your test)
    mock_check_errors.return_value = "Test Error: Sensor 1 Offline"
    response = client.get("/dashboard/")
    assert response.status_code == 200
    assert b"SYSTEM ALERT" in response.data


@patch("app.routes.dashboard.check_for_system_errors")
def test_dashboard_shows_no_alert_on_success(mock_check_errors, client):
    # ... (rest of your test)
    mock_check_errors.return_value = None
    response = client.get("/dashboard/")
    assert response.status_code == 200
    assert b"SYSTEM ALERT" not in response.data
    assert b"Parking Occupancy" in response.data

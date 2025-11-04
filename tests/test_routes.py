import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from run import create_app

def test_route_health():
    app = create_app()
    client = app.test_client()
    for route in ["/auth/login", "/entry/", "/exit/", "/dashboard/"]:
        res = client.get(route)
        assert res.status_code == 200

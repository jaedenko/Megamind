import base64, os
os.environ["APP_PASSWORD"] = "right"
from fastapi.testclient import TestClient
from megamind.main import app, FAILS

c = TestClient(app)
auth = lambda p: {"authorization": "Basic " + base64.b64encode(f"u:{p}".encode()).decode()}

def test_gate():
    FAILS.clear()
    assert c.get("/", headers=auth("right")).headers["x-frame-options"] == "DENY"
    assert c.post("/cluster", headers={**auth("right"), "sec-fetch-site": "cross-site"}).status_code == 403
    for _ in range(10):
        assert c.get("/", headers=auth("wrong")).status_code == 401
    assert c.get("/", headers=auth("right")).status_code == 429

if __name__ == "__main__":
    test_gate(); print("ok")

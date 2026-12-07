from fastapi.testclient import TestClient

def test_auto_edit_disabled(backend, monkeypatch):
    monkeypatch.delenv("AUTO_EDIT_TOKEN", raising=False)
    assert TestClient(backend().app).post("/api/auto-edit", json={"url":"https://x.com/test/status/1"}).status_code == 503

def test_auto_edit_requires_token(backend, monkeypatch):
    monkeypatch.setenv("AUTO_EDIT_TOKEN", "test-secret")
    assert TestClient(backend().app).post("/api/auto-edit", json={"url":"https://x.com/test/status/1"}).status_code == 401

def test_auto_edit_requires_transcription_key(backend, monkeypatch):
    monkeypatch.setenv("AUTO_EDIT_TOKEN", "test-secret")
    assert TestClient(backend().app).post("/api/auto-edit", headers={"Authorization":"Bearer test-secret"}, json={"url":"https://x.com/test/status/1"}).status_code == 503

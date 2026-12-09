import pytest

from app import create_app
from app.config import Config, ConfigError


@pytest.fixture
def client():
    cfg = Config("test-secret", "postgresql://u:p@127.0.0.1:1/none", "redis://127.0.0.1:1/0")
    return create_app(cfg).test_client()


def test_health_ok(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json()["status"] == "ok"


def test_ready_degraded_when_db_down(client):
    assert client.get("/health/ready").status_code == 503


def test_config_requires_env():
    with pytest.raises(ConfigError):
        Config.from_env({})


def test_config_from_env():
    cfg = Config.from_env({"JWT_SECRET_KEY": "s", "DATABASE_URL": "d", "REDIS_URL": "r"})
    assert cfg.database_url == "d"

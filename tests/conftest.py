import pytest

from fastapi.testclient import TestClient
from main import app


@pytest.fixture(scope="module")
def test_client():
    """
    creating a client through which endpoints will be twitched
    """
    with TestClient(app) as client:
        yield client


__all__ = ["test_client"]

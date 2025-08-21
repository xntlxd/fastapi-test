from .conftest import test_client

class TestAPI:
    """
    Create a separate class to group the test
    """

    def test_root(self, test_client):
        response = test_client.get("/")
        assert response.status_code == 200
        
        data = response.json()
        assert len(data) != 0